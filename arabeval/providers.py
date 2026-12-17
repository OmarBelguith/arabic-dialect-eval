"""Thin provider adapters. Each returns a dict:
{"text", "input_tokens", "output_tokens", "latency_s", "stop_reason"}.

Model ids are passed on the command line as provider:model, e.g.
  anthropic:claude-opus-5-5   openai:<model id>   mistral:mistral-large-latest
Check current ids with each provider's models list before a run.
"""
import os
import time


class Provider:
    name = "base"

    def __init__(self, model, effort=None):
        import threading
        self.model = model
        self.effort = effort
        self.min_interval = 0.0  # seconds between call starts; set via set_rpm
        self._next = 0.0
        self._lock = threading.Lock()

    def set_rpm(self, rpm):
        self.min_interval = 60.0 / rpm if rpm else 0.0
        return self

    def pace(self):
        """Block until this provider may start another call (rate limit)."""
        if not self.min_interval:
            return
        with self._lock:
            now = time.time()
            wait = self._next - now
            self._next = max(now, self._next) + self.min_interval
        if wait > 0:
            time.sleep(wait)

    @property
    def family(self):
        """Model vendor, used so a judge never grades its own vendor."""
        return self.name

    @property
    def slug(self):
        return f"{self.name}:{self.model}"

    def complete(self, system, user, max_tokens=1024):
        raise NotImplementedError


class OpenAIProvider(Provider):
    name = "openai"

    def __init__(self, model, effort=None):
        super().__init__(model, effort)
        from openai import OpenAI
        self.client = OpenAI()

    def complete(self, system, user, max_tokens=1024):
        t = time.time()
        kwargs = dict(model=self.model, instructions=system, input=user,
                      max_output_tokens=max_tokens)
        if self.effort:
            kwargs["reasoning"] = {"effort": self.effort}
        r = self.client.responses.create(**kwargs)
        u = getattr(r, "usage", None)
        return {
            "text": r.output_text or "",
            "input_tokens": getattr(u, "input_tokens", None),
            "output_tokens": getattr(u, "output_tokens", None),
            "latency_s": round(time.time() - t, 3),
            "stop_reason": getattr(r, "status", None),
        }


class AnthropicProvider(Provider):
    name = "anthropic"

    def __init__(self, model, effort=None):
        super().__init__(model, effort or "medium")
        import anthropic
        self.client = anthropic.Anthropic()

    def complete(self, system, user, max_tokens=1024):
        t = time.time()
        # No refusal fallback on purpose: a fallback would answer with a
        # different model and contaminate the scores. Refusals are recorded.
        r = self.client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            system=system,
            messages=[{"role": "user", "content": user}],
            output_config={"effort": self.effort},
        )
        text = "".join(b.text for b in r.content if getattr(b, "type", "") == "text")
        return {
            "text": text,
            "input_tokens": r.usage.input_tokens,
            "output_tokens": r.usage.output_tokens,
            "latency_s": round(time.time() - t, 3),
            "stop_reason": r.stop_reason,
        }


class MistralProvider(Provider):
    name = "mistral"

    def __init__(self, model, effort=None):
        super().__init__(model, effort)
        try:
            from mistralai.client import Mistral
        except ImportError:  # older SDK layout
            from mistralai import Mistral
        self.client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

    def complete(self, system, user, max_tokens=1024):
        t = time.time()
        r = self.client.chat.complete(
            model=self.model,
            max_tokens=max_tokens,
            messages=[{"role": "system", "content": system},
                      {"role": "user", "content": user}],
        )
        c = r.choices[0]
        return {
            "text": c.message.content or "",
            "input_tokens": getattr(r.usage, "prompt_tokens", None),
            "output_tokens": getattr(r.usage, "completion_tokens", None),
            "latency_s": round(time.time() - t, 3),
            "stop_reason": getattr(c, "finish_reason", None),
        }


class OpenRouterProvider(Provider):
    """One key for every vendor. Model ids look like openai/gpt-6.3-astra;
    list them with: curl https://openrouter.ai/api/v1/models"""
    name = "openrouter"

    def __init__(self, model, effort=None):
        super().__init__(model, effort)
        from openai import OpenAI
        self.client = OpenAI(base_url="https://openrouter.ai/api/v1",
                             # In Claude cloud sessions the key is a network secret added by the proxy.
                             api_key=os.environ.get("OPENROUTER_API_KEY", "set-by-network-secret"))

    @property
    def family(self):
        return self.model.split("/")[0]

    def complete(self, system, user, max_tokens=1024):
        t = time.time()
        kwargs = dict(model=self.model, max_tokens=max_tokens,
                      messages=[{"role": "system", "content": system},
                                {"role": "user", "content": user}])
        extra = {"usage": {"include": True}}  # ask OpenRouter to report cost
        if self.effort:
            extra["reasoning"] = {"effort": self.effort}
        kwargs["extra_body"] = extra
        r = self.client.chat.completions.create(**kwargs)
        c = r.choices[0]
        u = getattr(r, "usage", None)
        return {
            "text": c.message.content or "",
            "input_tokens": getattr(u, "prompt_tokens", None),
            "output_tokens": getattr(u, "completion_tokens", None),
            "latency_s": round(time.time() - t, 3),
            "stop_reason": getattr(c, "finish_reason", None),
            "cost_usd": getattr(u, "cost", None),
        }


class MockProvider(Provider):
    """Offline provider for tests and dry runs. It 'understands' MSA and
    nothing else, and always replies in MSA, so the report shows a gap."""
    name = "mock"

    def complete(self, system, user, max_tokens=1024):
        import json
        from .source import build_items
        by_text = {r["text"]: r for r in build_items()}
        if user.startswith("Customer message:"):  # acting as a judge
            out = {"reply_dialect": "msa", "reply_script": "arabic",
                   "register": "partial", "helpful": 3, "understood": True,
                   "reason": "mock"}
            gold = user.split("Gold register of the customer message: ")[1].split("\n")[0]
            if json.loads(gold)["variety"] == "msa":
                out["register"] = "match"
            text = json.dumps(out)
        elif "language-understanding" in system:
            row = by_text.get(user)
            if row and row["variety"] == "msa":
                text = json.dumps({"intent": row["intent"], "dialect": "msa", "slots": row["slots"]})
            else:
                text = '```json\n{"intent": "speak_to_human", "dialect": "msa", "slots": {}}\n```'
        else:
            text = "شكرًا لتواصلك معنا، سنساعدك في أقرب وقت."
        return {"text": text, "input_tokens": 0, "output_tokens": 0,
                "latency_s": 0.0, "stop_reason": "end_turn",
                "cost_usd": float(os.environ.get("MOCK_COST_USD", "0"))}


PROVIDERS = {p.name: p for p in (OpenAIProvider, AnthropicProvider, MistralProvider, OpenRouterProvider, MockProvider)}


def make(spec, effort=None):
    name, _, model = spec.partition(":")
    if name not in PROVIDERS or not model:
        raise SystemExit(f"bad model spec {spec!r}; use provider:model with provider in {list(PROVIDERS)}")
    return PROVIDERS[name](model, effort)
