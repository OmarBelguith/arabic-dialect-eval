# arabeval: does your LLM still understand Arabic when customers stop writing MSA?

A small, paired eval for Arabic customer-support assistants. The same 20 requests are written in 7 varieties:

`msa` · `tunisian` · `egyptian` · `levantine` · `gulf` · `arabizi` (Latin script + digits) · `codeswitch` (Arabic mixed with French or English)

Because only the variety changes, **MSA score minus dialect score = the dialect gap** for that model.

The items, human judgements and leaderboard are also on Hugging Face: [omarbelghith/arabic-dialect-eval](https://huggingface.co/datasets/omarbelghith/arabic-dialect-eval).

## What it measures

| task | metric | how |
|---|---|---|
| `understand` | intent accuracy, slot accuracy, dialect ID | model returns JSON, scored exactly |
| `reply` | register match, helpfulness | free reply, graded by judges from *other* providers |
| `reply_mirror` | register match when told to mirror the customer | same, with one extra instruction |

The interesting number is often not "did it understand" but "did it answer a Tunisian customer in Tunisian, or switch to MSA or French".

## Quick start

```bash
pip install -e ".[all,dev]"
pytest                                   # offline, uses a mock provider
# put OPENAI_API_KEY=..., ANTHROPIC_API_KEY=..., MISTRAL_API_KEY=... in .env (git-ignored)
# or `ant auth login` for Anthropic

# smoke test on 7 items first
python -m arabeval run --limit 7 --model anthropic:claude-opus-5-5

# full run (140 items x 3 tasks per model)
python -m arabeval run \
  --model openai:<current flagship id> \
  --model anthropic:claude-opus-5-5 \
  --model mistral:mistral-large-latest
python -m arabeval judge --judge anthropic:claude-opus-5-5 --judge openai:<id> --judge mistral:mistral-large-latest
python -m arabeval report                # -> results/leaderboard.md, results/summary.json
```

Check each provider's current model ids before a run (they change often). Runs resume: rerunning only retries missing or failed calls.
**Spend cap:** `run` and `judge` stop at `--max-usd` (default $5) of total recorded spend in `results/`, across restarts. OpenRouter reports the real cost per call; each row is saved as soon as its call returns, so a killed run still counts what it spent, and a lock file stops two runs on the same results folder at once. With N workers it can overshoot by at most N calls. Use `--rpm 20` on new OpenRouter accounts (20 requests/min per model). Cost tracking needs OpenRouter; with direct provider keys, set limits in each provider console.

Cost: 420 short calls per model plus up to 560 judge calls. Use `--effort low` and run `--limit 7` first to measure.

### With OpenRouter (one key for all vendors)

```bash
echo "OPENROUTER_API_KEY=sk-or-..." >> .env
curl -s https://openrouter.ai/api/v1/models | python -c "import json,sys;[print(m['id']) for m in json.load(sys.stdin)['data'] if m['id'].split('/')[0] in ('openai','anthropic','mistralai')]"
python -m arabeval run --model openrouter:openai/gpt-6.3-astra --model openrouter:<anthropic id> --model openrouter:<mistral id>
python -m arabeval judge --judge openrouter:openai/gpt-6.3-astra --judge openrouter:<anthropic id>
python -m arabeval report
```

Cross-judging uses the vendor in the id, so `openrouter:anthropic/...` never judges an Anthropic reply.

## Hard split (v0.2 draft)

Every model scored 100% on `understand` in v0.1, so `data/items_hard.jsonl` adds 10 scenarios x 7 varieties = 70 paired items built to break keyword matching: negation ("I don't want a refund, I want it fixed"), a neighbouring intent named in the message, requests that never use the obvious keyword, and slot traps (numbers in words, Arabic-Indic digits, a phone number next to the amount, a weekday in French). Each row lists its `traps`. All items are draft until native review.

```bash
python -m arabeval run --tasks understand --data data/items_hard.jsonl --out results/hard --model openrouter:<id>
python -m arabeval report --data data/items_hard.jsonl --out results/hard
```

`scripts/run_hard.sh` runs exactly this for the three v0.1 models with a $0.70 spend cap. Understand-only on the hard split is 70 calls per model, roughly $0.10 to $0.35 per model at v0.1 prices.

## Design choices

- **Paired items**, identical slot values across varieties.
- **English system prompt**, as most production assistants use.
- **Cross-judging**: a reply is never graded by the same provider's model when another judge is available; scores are averaged across judges.
- **No refusal fallback**: a fallback would answer with a different model; refusals are counted instead.
- **No real user data.** Every item was written for this kit.

## Status

v0.1, **draft data**. Items need native-speaker review per variety before a public release (see `docs/REVIEW.md`). Why this set exists and how it differs from AraDiCE, DialectalArabicMMLU, TounsiBench and recent Arabizi work: `docs/gap-analysis.md`.

## Layout

```
arabeval/source.py     dataset source of truth (20 intents x 7 varieties)
arabeval/prompts.py    task + judge prompts
arabeval/providers.py  OpenAI (Responses API), Anthropic (Messages API), Mistral, mock
arabeval/core.py       run / judge / score / report
data/items.jsonl       exported dataset (python -m arabeval export)
docs/                  gap analysis, review guide, dataset card, write-up draft
```

License: code MIT, data CC BY 4.0 (proposed).
