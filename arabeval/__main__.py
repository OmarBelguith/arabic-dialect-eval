"""CLI.

  python -m arabeval export                      # write data/items.jsonl and data/items_hard.jsonl
  python -m arabeval run   --model anthropic:claude-opus-5-5 --model mistral:mistral-large-latest ...
  python -m arabeval judge --judge anthropic:claude-opus-5-5 --judge openai:<id>
  python -m arabeval report
"""
import argparse
import json
from pathlib import Path

from . import core
from .providers import make
from .source import build_items

ROOT = Path(__file__).resolve().parent.parent


def load_dotenv(path=ROOT / ".env"):
    """Minimal .env loader (KEY=value lines); real env vars win."""
    import os
    if path.exists():
        for line in path.read_text().splitlines():
            k, sep, v = line.strip().partition("=")
            if sep and not k.startswith("#"):
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def main(argv=None):
    load_dotenv()
    ap = argparse.ArgumentParser(prog="arabeval")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("export")
    r = sub.add_parser("run")
    r.add_argument("--model", action="append", required=True, help="provider:model, repeatable")
    r.add_argument("--tasks", default="understand,reply,reply_mirror")
    r.add_argument("--effort", default=None, help="reasoning effort passed to providers that support it")
    r.add_argument("--limit", type=int, default=None, help="only the first N items (smoke test)")
    j = sub.add_parser("judge")
    j.add_argument("--judge", action="append", required=True)
    sub.add_parser("report")
    for p in (r, j):
        p.add_argument("--workers", type=int, default=4)
        p.add_argument("--rpm", type=float, default=None,
                       help="max requests per minute per model (OpenRouter new accounts: 20)")
        p.add_argument("--max-usd", type=float, default=5.0,
                       help="hard cap on total spend (run + judge) recorded in --out; default 5")
    for p in sub.choices.values():
        p.add_argument("--data", default=None, help="items.jsonl (default: built-in source)")
        p.add_argument("--out", default=str(ROOT / "results"))
    a = ap.parse_args(argv)

    if a.cmd == "export":
        from .source_hard import build_hard_items
        for rows, name in ((build_items(), "items.jsonl"), (build_hard_items(), "items_hard.jsonl")):
            path = ROOT / "data" / name
            path.parent.mkdir(exist_ok=True)
            path.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in rows), encoding="utf-8")
            print(f"wrote {len(rows)} items to {path}")
        return
    items = core.load_items(a.data)
    if a.cmd == "run":
        items = items[: a.limit] if a.limit else items
        tasks = a.tasks.split(",")
        with core.RunLock(a.out):
            budget = core.Budget(a.max_usd, a.out)
            for spec in a.model:
                prov = make(spec, a.effort).set_rpm(a.rpm)
                path, n, errs = core.run(prov, items, tasks, a.out, a.workers, budget)
                print(f"{spec}: {n} calls, {errs} errors -> {path}")
        print(f"spent so far: ${budget.spent:.2f} of ${a.max_usd:.2f} cap")
    elif a.cmd == "judge":
        with core.RunLock(a.out):
            budget = core.Budget(a.max_usd, a.out)
            judges = [make(s).set_rpm(a.rpm) for s in a.judge]
            path, n, errs = core.judge(judges, items, a.out, a.workers, budget)
        print(f"{n} judgements, {errs} errors -> {path}")
        print(f"spent so far: ${budget.spent:.2f} of ${a.max_usd:.2f} cap")
    elif a.cmd == "report":
        print(f"wrote {core.report(items, a.out)}")


if __name__ == "__main__":
    main()
