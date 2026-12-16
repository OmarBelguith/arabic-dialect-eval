---
language:
- ar
- fr
- en
license: cc-by-4.0
task_categories:
- text-classification
- text-generation
tags:
- arabic
- dialects
- arabizi
- code-switching
- tunisian
- egyptian
- levantine
- gulf
- evaluation
size_categories:
- n<1K
pretty_name: Arabic Dialect Support Eval (paired)
---

# Arabic Dialect Support Eval (paired), v0.1

140 short customer-support messages: 20 intents, each written in MSA, Tunisian, Egyptian, Levantine and Gulf Arabic, in Arabizi, and in Arabic code-switched with French or English. Meaning and slot values are identical across the 7 versions of an intent, so score differences isolate the effect of the variety.

## Fields
`id`, `intent` (20 labels), `variety`, `base_dialect` (spoken dialect behind Arabizi/code-switch rows), `script` (arabic/latin/mixed), `text`, `slots` (order_id, amount, day, size when present), `review_status`.

## Intended use
Evaluating LLMs and NLU systems on intent routing, slot extraction, dialect identification and reply register for Arabic-speaking customers. Not a training set; it is small on purpose.

## Collection
Written from scratch for this dataset. No real customer messages or personal data. Reviewed by native speakers per variety (see `review_status`).

## Limitations
- 20 items per variety: wide confidence intervals; use for gaps and failure modes, not fine-grained ranking.
- One sub-variety per dialect label (e.g. "levantine" leans Lebanese, "gulf" leans Saudi/Emirati).
- Arabizi spelling is not standardised; we use common conventions.

## Code
Harness and results: <repo link>
