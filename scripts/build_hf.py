"""Build the Hugging Face dataset folder in dist/hf from data/ and results/.

  python scripts/build_hf.py
  huggingface-cli upload <hf-user>/arabic-dialect-eval dist/hf . --repo-type dataset
"""
import json
import shutil
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "hf"
VARIETIES = ["msa", "tunisian", "egyptian", "levantine", "gulf", "arabizi", "codeswitch"]
GITHUB = "https://github.com/OmarBelguith/arabic-dialect-eval"

items = [json.loads(l) for l in open(ROOT / "data/items.jsonl", encoding="utf-8")]
summary = json.load(open(ROOT / "results/summary.json", encoding="utf-8"))

# review coverage per variety (scored items only)
reviewed, scored = Counter(), Counter()
for it in items:
    if it["review_status"].startswith("rejected"):
        continue
    scored[it["variety"]] += 1
    if it["review_status"].startswith("reviewed"):
        reviewed[it["variety"]] += 1
n_rejected = sum(it["review_status"].startswith("rejected") for it in items)


def col(v):
    mark = "" if reviewed[v] == scored[v] else ("*" if reviewed[v] else "†")
    return v + mark


def pct(x):
    return "–" if x is None else f"{100 * x:.0f}"


def short(m):
    return m.split(":", 1)[1].split("/", 1)[1]


def table(metric, fmt=pct):
    rows = ["| model | " + " | ".join(col(v) for v in VARIETIES) + " | worst-case gap vs MSA |",
            "|---|" + "---|" * (len(VARIETIES) + 1)]
    def gap(m):
        g = summary["models"][m][metric]["gap"]
        return float("inf") if g is None else g
    ms = sorted(summary["models"], key=gap)  # smallest gap first
    for m in ms:
        d = summary["models"][m][metric]
        rows.append(f"| {short(m)} | " + " | ".join(fmt(d[v]) for v in VARIETIES) + f" | {fmt(d['gap'])} |")
    return "\n".join(rows)


ha = summary.get("human_agreement", {})
card = f"""---
language:
- ar
- fr
- en
license: cc-by-4.0
pretty_name: Arabic Dialect Support Eval
size_categories:
- n<1K
task_categories:
- text-classification
- text-generation
tags:
- arabic
- arabic-dialects
- arabizi
- code-switching
- tunisian
- egyptian
- levantine
- gulf
- llm-evaluation
- leaderboard
configs:
- config_name: default
  data_files:
  - split: test
    path: data/items.jsonl
- config_name: hard
  data_files:
  - split: test
    path: data/items_hard.jsonl
- config_name: human_judgements
  data_files:
  - split: test
    path: data/human_judgements.jsonl
---

# Arabic Dialect Support Eval

**Your Arabic assistant understands dialect. Does it answer in it?**

140 customer-support messages: 20 requests, each written 7 ways with the same meaning and the same order numbers:
MSA, Tunisian, Egyptian, Levantine, Gulf, Arabizi (Arabic in Latin letters), and Arabic mixed with French or English.
Because only the variety changes, *MSA score minus dialect score* is a clean dialect gap for any model.

Harness, prompts and every raw model output: [{GITHUB}]({GITHUB})

## Leaderboard (v0.1, 17 Dec 2026)

Register match = the reply is in the customer's own variety (for Arabizi: also Latin script). Judged by two small LLM judges from other vendors (no model grades its own vendor).

### Register match, % (system prompt does not mention dialect)

{table("reply_register")}

### Register match, % (system prompt adds: "reply in the customer's dialect and script")

{table("reply_mirror_register")}

### Dialect identification accuracy, %

{table("dialect")}

Intent and slot accuracy were 100% in every variety for all three models, so understanding is saturated at this difficulty. The `hard` config (v0.2 draft) adds harder items; see below.

**Review status.** † = items not yet reviewed by a native speaker (preliminary). * = partly reviewed (the Tunisian-based Arabizi and code-switched items are reviewed). Tunisian items are native-reviewed; {n_rejected} items were rejected in review and are excluded from scoring. Egyptian, Levantine and Gulf reviewers are welcome: open a discussion.

**Judge check.** A native Tunisian speaker labelled {ha.get("n_replies", 0)} replies blind; the judges' match/no-match call agreed on {ha.get("binary", 0)} of {ha.get("n_verdicts", 0)} verdicts.

Models were called through OpenRouter on 17 Dec 2026 with low reasoning effort: GPT-6.3 Astra, Claude Sonnet 5.5, Mistral Large 4. Judges: Claude Haiku 5.5 and GPT-6 Luna.

## Key findings
- All three models **understood** every request in every variety.
- Without being told, they often **answered in a different register**: Mistral Large 4 replied to Levantine customers in Levantine 2% of the time; GPT-6.3 Astra replied in Arabizi to Arabizi customers 21% of the time.
- **One sentence in the system prompt** closes most of the gap (e.g. Mistral Levantine 2% → 65%, GPT Arabizi 21% → 79%).

## Data fields
| field | description |
|---|---|
| `id` | `<intent>__<variety>` |
| `intent` | one of 20 support intents |
| `variety` | msa, tunisian, egyptian, levantine, gulf, arabizi, codeswitch |
| `base_dialect` | spoken dialect behind the text (for arabizi/codeswitch) |
| `script` | arabic, latin, mixed |
| `text` | the customer message |
| `slots` | gold values that must be extracted (order_id, amount, day, size) |
| `split`, `traps` | hard config only: `hard`, and the list of traps the item tests |
| `review_status` | `draft`, `reviewed:<reviewer>`, or `rejected:<reviewer>` (excluded from scoring) |

## Hard split (`hard` config, v0.2 draft)

70 more messages: 10 scenarios x the same 7 varieties, built so that keyword matching fails. Each row lists its `traps`:
- **negation**: "I don't want a refund, I want it repaired"
- **confusable intent**: the message names a neighbouring intent (refund, cancel, blocked card) that is not the request
- **implicit**: the obvious keyword never appears ("I explained it three times to this machine")
- **slot traps**: amounts in words or Arabic-Indic digits, a phone number next to the amount, a weekday in French

Gold slots are normalised (Latin digits, English lowercase weekday). The 15 Tunisian-based hard items are native-reviewed; the rest are draft.

First run (17 Dec 2026, understand task only): GPT-6.3 Astra and Claude Sonnet 5.5 scored 100% intent and slot accuracy on every variety, so negation, confusable intents and slot traps did not trip frontier models either. Mistral Large 4 missed one Tunisian Arabizi item: it reasoned until the 4,096-token limit and returned no answer. Dialect ID was the hardest part: Claude Sonnet 5.5 got Gulf right 70% of the time, Mistral Large 4 got Levantine 70%. Full table: `results/hard/leaderboard.md` on GitHub.

`human_judgements` config: blind native labels (match / partial / mismatch) for model replies, used to validate the LLM judges.

```python
from datasets import load_dataset
ds = load_dataset("<this repo id>", split="test")
ds = ds.filter(lambda r: not r["review_status"].startswith("rejected"))
```

## How it was made
All messages were written from scratch for this dataset. No real customer data. Tunisian items reviewed by a native speaker; other dialects pending.

## Limitations
- 20 items per variety: wide confidence intervals. Use it to find gaps and failure modes, not to rank close models.
- One sub-variety per label ("levantine" leans Lebanese, "gulf" leans Saudi/Emirati).
- Arabizi spelling is not standardised.
- LLM judges, checked against one native speaker on Tunisian only.

## Citation
```
@misc{{belghith2026arabicdialectsupport,
  title  = {{Arabic Dialect Support Eval: paired MSA, dialect, Arabizi and code-switched support messages}},
  author = {{Belghith, Omar}},
  year   = {{2026}},
  url    = {{{GITHUB}}}
}}
```
"""

if OUT.exists():
    shutil.rmtree(OUT)
(OUT / "data").mkdir(parents=True)
(OUT / "results").mkdir()
(OUT / "README.md").write_text(card, encoding="utf-8")
shutil.copy(ROOT / "data/items.jsonl", OUT / "data/items.jsonl")
shutil.copy(ROOT / "data/items_hard.jsonl", OUT / "data/items_hard.jsonl")
shutil.copy(ROOT / "data/human_judgements.jsonl", OUT / "data/human_judgements.jsonl")
for f in ["leaderboard.md", "summary.json"]:
    shutil.copy(ROOT / "results" / f, OUT / "results" / f)
print(f"wrote {OUT}")
