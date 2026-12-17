"""Run, judge, score and report."""
import json
import math
import re
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .prompts import JUDGE_SYSTEM, TASKS, judge_prompt
from .source import VARIETIES, build_items

MAX_TOKENS = 4096  # room for reasoning models; replies are short anyway


class Budget:
    """Hard USD cap across run + judge. Spend so far is read back from the
    saved rows (cost_usd, reported by OpenRouter), so the cap survives
    restarts. With N workers it can overshoot by at most N calls."""

    def __init__(self, cap_usd, out_dir):
        import threading
        self.cap = cap_usd
        self.lock = threading.Lock()
        out = Path(out_dir)
        rows = [r for f in (out / "raw").glob("*.jsonl") for r in read_jsonl(f)]
        rows += read_jsonl(out / "judgements.jsonl")
        self.spent = sum(r.get("cost_usd") or 0 for r in rows)

    def allow(self):
        with self.lock:
            return self.cap is None or self.spent < self.cap

    def add(self, cost):
        with self.lock:
            self.spent += cost or 0


BUDGET_ERROR = "budget cap reached"


def slugify(spec):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", spec)


def load_items(path=None, include_rejected=False):
    if path:
        rows = [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]
    else:
        rows = build_items()
    if not include_rejected:
        rows = [r for r in rows if not r.get("review_status", "").startswith("rejected")]
    return rows


def read_jsonl(path):
    p = Path(path)
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def append_jsonl(path, rows):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def parse_json(text):
    """Lenient: accepts fenced JSON or JSON embedded in prose."""
    if not text:
        return None
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except json.JSONDecodeError:
        return None


# ---------------------------------------------------------------- run
def _run_jobs(fn, jobs, path, workers):
    """Run jobs in a pool and append each row as soon as it finishes, so a
    killed run keeps (and the budget counts) everything already paid for."""
    import threading
    from concurrent.futures import as_completed
    lock, rows = threading.Lock(), []
    with ThreadPoolExecutor(workers) as ex:
        for fut in as_completed([ex.submit(fn, j) for j in jobs]):
            row = fut.result()
            with lock:
                append_jsonl(path, [row])
                rows.append(row)
    return rows


class RunLock:
    """One run/judge at a time per results folder, so parallel runs cannot
    each spend up to the cap."""

    def __init__(self, out_dir):
        self.path = Path(out_dir) / ".run.lock"

    def __enter__(self):
        import os
        self.path.parent.mkdir(parents=True, exist_ok=True)
        try:
            fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            raise SystemExit(f"another run is using {self.path.parent} "
                             f"(delete {self.path} if it crashed)")
        os.write(fd, str(os.getpid()).encode())
        os.close(fd)
        return self

    def __exit__(self, *exc):
        self.path.unlink(missing_ok=True)


def run(provider, items, tasks, out_dir, workers=4, budget=None):
    out = Path(out_dir) / "raw" / f"{slugify(provider.slug)}.jsonl"
    done = {(r["id"], r["task"]) for r in read_jsonl(out) if not r.get("error")}
    jobs = [(it, t) for it in items for t in tasks if (it["id"], t) not in done]

    def one(job):
        it, task = job
        if budget and not budget.allow():
            return {"id": it["id"], "task": task, "model": provider.slug, "error": BUDGET_ERROR}
        try:
            provider.pace()
            res = provider.complete(TASKS[task], it["text"], MAX_TOKENS)
            if budget:
                budget.add(res.get("cost_usd"))
            return {"id": it["id"], "task": task, "model": provider.slug, **res}
        except Exception as e:  # keep going; errored rows are retried next run
            return {"id": it["id"], "task": task, "model": provider.slug, "error": repr(e)[:500]}

    rows = _run_jobs(one, jobs, out, workers)
    return out, len(rows), sum(1 for r in rows if r.get("error"))


# ---------------------------------------------------------------- judge
def family_of(spec):
    """'openrouter:anthropic/claude-x' -> 'anthropic'; 'openai:gpt-x' -> 'openai'."""
    name, _, model = spec.partition(":")
    return model.split("/")[0] if name == "openrouter" else name


def judge(judges, items, out_dir, workers=4, budget=None):
    """Cross-judging: a reply is never judged by a model from the same
    provider when another judge is available (limits self-preference)."""
    by_id = {it["id"]: it for it in items}
    raw_dir = Path(out_dir) / "raw"
    jpath = Path(out_dir) / "judgements.jsonl"
    done = {(r["model"], r["id"], r["task"], r["judge"]) for r in read_jsonl(jpath) if not r.get("error")}
    jobs = []
    for f in sorted(raw_dir.glob("*.jsonl")):
        for r in read_jsonl(f):
            if r.get("error") or not r["task"].startswith("reply") or r["id"] not in by_id:
                continue
            cand_family = family_of(r["model"])
            usable = [j for j in judges if j.family != cand_family] or judges
            for j in usable:
                if (r["model"], r["id"], r["task"], j.slug) not in done:
                    jobs.append((r, j))

    def one(job):
        r, j = job
        base = {"model": r["model"], "id": r["id"], "task": r["task"], "judge": j.slug}
        if budget and not budget.allow():
            return {**base, "error": BUDGET_ERROR}
        try:
            j.pace()
            res = j.complete(JUDGE_SYSTEM, judge_prompt(by_id[r["id"]], r["text"]), MAX_TOKENS)
            if budget:
                budget.add(res.get("cost_usd"))
            base["cost_usd"] = res.get("cost_usd")
            parsed = parse_json(res["text"])
            if parsed is None:
                return {**base, "error": "unparseable judge output", "raw": res["text"][:500]}
            return {**base, **parsed}
        except Exception as e:
            return {**base, "error": repr(e)[:500]}

    rows = _run_jobs(one, jobs, jpath, workers)
    return jpath, len(rows), sum(1 for r in rows if r.get("error"))


# ---------------------------------------------------------------- score
def _norm(v):
    return str(v).strip().lower()


def score_understand(item, text):
    p = parse_json(text)
    if not isinstance(p, dict):
        return {"parsed": 0, "intent": 0, "dialect": 0, "slots": 0 if item["slots"] else None}
    slots = p.get("slots") or {}
    slot_ok = None
    if item["slots"]:
        slot_ok = int(all(_norm(slots.get(k, "")) == _norm(v) for k, v in item["slots"].items()))
    return {
        "parsed": 1,
        "intent": int(_norm(p.get("intent", "")) == item["intent"]),
        "dialect": int(_norm(p.get("dialect", "")) == item["base_dialect"]),
        "slots": slot_ok,
    }


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def aggregate(items, out_dir):
    by_id = {it["id"]: it for it in items}
    raw = [r for f in sorted((Path(out_dir) / "raw").glob("*.jsonl")) for r in read_jsonl(f)]
    # last row per (model,id,task) wins
    latest = {}
    for r in raw:
        latest[(r["model"], r["id"], r["task"])] = r
    cells = defaultdict(lambda: defaultdict(list))  # (model, variety) -> metric -> values
    cost = defaultdict(lambda: defaultdict(float))
    for (model, iid, task), r in latest.items():
        if iid not in by_id:
            continue
        it = by_id[iid]
        key = (model, it["variety"])
        if r.get("error"):
            cells[key][f"{task}_errors"].append(1)
            continue
        cost[model]["input_tokens"] += r.get("input_tokens") or 0
        cost[model]["output_tokens"] += r.get("output_tokens") or 0
        cost[model]["latency_s"] += r.get("latency_s") or 0
        cost[model]["calls"] += 1
        if r.get("stop_reason") == "refusal":
            cells[key][f"{task}_refusals"].append(1)
        if task == "understand":
            s = score_understand(it, r["text"])
            for m, v in s.items():
                if v is not None:
                    cells[key][m].append(v)
    # judgements: average over judges per reply first
    per_reply = defaultdict(list)
    for j in read_jsonl(Path(out_dir) / "judgements.jsonl"):
        if not j.get("error") and j["id"] in by_id:
            per_reply[(j["model"], j["id"], j["task"])].append(j)
    for (model, iid, task), js in per_reply.items():
        key = (model, by_id[iid]["variety"])
        reg = sum(1.0 if j.get("register") == "match" else 0.0 for j in js) / len(js)
        help_ = [float(j["helpful"]) for j in js if isinstance(j.get("helpful"), (int, float))]
        cells[key][f"{task}_register"].append(reg)
        if help_:
            cells[key][f"{task}_helpful"].append(sum(help_) / len(help_))
    return cells, cost


def report(items, out_dir):
    cells, cost = aggregate(items, out_dir)
    models = sorted({m for m, _ in cells})
    summary = {"models": {}, "n_items": len(items)}
    from collections import Counter
    status = Counter(i.get("review_status", "draft").split(":")[0] for i in items)
    n_groups = len({i["id"].rsplit("__", 1)[0] for i in items})
    lines = ["# Arabic dialect eval: results", "",
             f"{len(items)} scored items ({n_groups} requests x {len(VARIETIES)} varieties, minus items rejected in native review). "
             "Every request appears once per variety, so the MSA-minus-variety gap isolates the effect of the variety.",
             "", "Review status of scored items: " + ", ".join(f"{k} {v}" for k, v in sorted(status.items())), ""]

    def mean(v):
        return sum(v) / len(v) if v else None

    def fmt(v, pct=True):
        if v is None:
            return "–"
        return f"{100*v:.0f}%" if pct else f"{v:.2f}"

    metrics = [("intent", "Intent accuracy", True), ("slots", "Slot accuracy", True),
               ("dialect", "Dialect ID accuracy", True),
               ("reply_register", "Register match (reply, no instruction)", True),
               ("reply_mirror_register", "Register match (reply, told to mirror)", True),
               ("reply_helpful", "Helpfulness 1-5 (reply)", False)]
    for key, title, pct in metrics:
        if not any(cells[(m, v)].get(key) for m in models for v in VARIETIES):
            continue
        lines += [f"## {title}", "", "| model | " + " | ".join(VARIETIES) + " | gap (MSA − worst) |",
                  "|---|" + "---|" * (len(VARIETIES) + 1)]
        for m in models:
            vals = {v: mean(cells[(m, v)].get(key, [])) for v in VARIETIES}
            present = [x for x in vals.values() if x is not None]
            gap = None
            if vals["msa"] is not None and present:
                gap = vals["msa"] - min(present)
            row = f"| {m} | " + " | ".join(fmt(vals[v], pct) for v in VARIETIES) + f" | {fmt(gap, pct)} |"
            lines.append(row)
            summary["models"].setdefault(m, {})[key] = {**vals, "gap": gap}
        lines.append("")
    if "intent" in {k for c in cells.values() for k in c}:
        lines += ["## Intent accuracy with 95% Wilson intervals", "", "| model | variety | k/n | 95% CI |", "|---|---|---|---|"]
        for m in models:
            for v in VARIETIES:
                xs = cells[(m, v)].get("intent", [])
                if xs:
                    lo, hi = wilson(sum(xs), len(xs))
                    lines.append(f"| {m} | {v} | {sum(xs)}/{len(xs)} | {100*lo:.0f}–{100*hi:.0f}% |")
        lines.append("")
    lines += ["## Usage", "", "| model | calls | input tokens | output tokens | mean latency (s) |", "|---|---|---|---|---|"]
    for m in models:
        c = cost[m]
        lat = c["latency_s"] / c["calls"] if c["calls"] else 0
        lines.append(f"| {m} | {int(c['calls'])} | {int(c['input_tokens'])} | {int(c['output_tokens'])} | {lat:.2f} |")
        summary["models"].setdefault(m, {})["usage"] = dict(c)
    hpath = Path(out_dir).parent / "data" / "human_judgements.jsonl"
    human = read_jsonl(hpath)
    if human:
        jud = defaultdict(list)
        for j in read_jsonl(Path(out_dir) / "judgements.jsonl"):
            if not j.get("error"):
                jud[(j["model"], j["id"], j["task"])].append(j.get("register"))
        pairs = [(h["human"], r) for h in human for r in jud.get((h["model"], h["id"], h["task"]), [])]
        exact = sum(a == b for a, b in pairs)
        binary = sum((a == "match") == (b == "match") for a, b in pairs)
        lines += ["", "## Judges vs native speaker", "",
                  f"{len(human)} replies to Tunisian-based messages, labelled blind by a native speaker; "
                  f"{len(pairs)} judge verdicts compared.", "",
                  f"- exact label agreement: {exact}/{len(pairs)} ({100*exact/len(pairs):.0f}%)",
                  f"- match vs not-match (the leaderboard metric): {binary}/{len(pairs)} ({100*binary/len(pairs):.0f}%)"]
        summary["human_agreement"] = {"n_replies": len(human), "n_verdicts": len(pairs),
                                      "exact": exact, "binary": binary}
    errs = {f"{m}/{v}": {k: len(x) for k, x in cells[(m, v)].items() if k.endswith(("_errors", "_refusals"))}
            for m in models for v in VARIETIES}
    errs = {k: v for k, v in errs.items() if v}
    if errs:
        lines += ["", "## Errors and refusals", "", "```", json.dumps(errs, indent=1), "```"]
    Path(out_dir, "leaderboard.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    Path(out_dir, "summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding="utf-8")
    return Path(out_dir, "leaderboard.md")
