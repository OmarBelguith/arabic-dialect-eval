# DRAFT: Your Arabic chatbot understands MSA. Your customers don't write MSA.

*(numbers in [brackets] get filled from results/leaderboard.md after the real run; nothing here is published yet)*

Most Arabic LLM benchmarks test Modern Standard Arabic, or one dialect at a time, often with multiple choice. Real support inboxes in Tunis, Cairo, Beirut and Riyadh look different: "n7eb nraja3 flousi mta3 el commande 48213", "الorder 77120 delayed صار له أسبوع".

So I built a paired eval: 20 support requests, each written 7 ways (MSA, Tunisian, Egyptian, Levantine, Gulf, Arabizi, Arabic mixed with French/English). Same meaning, same order numbers. The only thing that changes is how a real person would write it.

## Results
- Intent accuracy: best model [X]% on MSA, [Y]% on Arabizi. Gap: [Z] points.
- Hardest variety: [..]
- Register: without being told, [model] answered Tunisian customers in MSA [N]% of the time. When told to mirror, [..].
- Arabizi: [..]
- Cost/latency per 1k requests: [..]

## What this means if you deploy an assistant in the region
1. Test on the dialects of your actual customers, not MSA.
2. Measure register, not just correctness. A correct MSA answer to a Tunisian customer still feels like a form letter.
3. One line in the system prompt ("answer in the customer's dialect and script") changes [..].

## Method
Paired items, English system prompt, exact-match scoring for intent/slots/dialect, cross-provider LLM judges for replies (no model grades itself), raw outputs published. Data: [HF link]. Code: [GitHub link].

## Limits
140 items, one sub-variety per dialect, draft-reviewed by [reviewers]. Treat it as a probe, not a leaderboard of record.
