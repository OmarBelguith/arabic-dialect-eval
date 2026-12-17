# DRAFT: Your Arabic chatbot understands MSA. Your customers don't write MSA.

*(numbers from the first real run, 17 Dec 2026, in results/leaderboard.md. Tunisian-based items are native-reviewed (5 rejected and excluded); Egyptian, Levantine and Gulf items still await review, so treat them as preliminary. Nothing here is published yet.)*

Most Arabic LLM benchmarks test Modern Standard Arabic, or one dialect at a time, often with multiple choice. Real support inboxes in Tunis, Cairo, Beirut and Riyadh look different: "n7eb nraja3 flousi mta3 el commande 48213", "الorder 77120 delayed صار له أسبوع".

So I built a paired eval: 20 support requests, each written 7 ways (MSA, Tunisian, Egyptian, Levantine, Gulf, Arabizi, Arabic mixed with French/English). Same meaning, same order numbers. The only thing that changes is how a real person would write it.

## Results (preliminary)
Models: GPT-6.3 Astra, Claude Sonnet 5.5, Mistral Large 4, all via OpenRouter at low reasoning effort.

- Understanding is solved at this difficulty: all three models got 100% intent and slot accuracy in every variety, Arabizi and code-switching included. The gap is not comprehension.
- The gap is register. Asked to just help the customer, Mistral Large 4 answered a Levantine customer in Levantine 2% of the time, Gulf 8%, Tunisian 19%; most of its dialect replies were MSA. GPT-6.3 Astra matched Tunisian 100% but Arabizi only 21% and Gulf 40%. Claude Sonnet 5.5 was the most even (50 to 90% across dialects).
- Hardest varieties: Gulf and Arabizi for every model.
- One line in the system prompt ("reply in the customer's dialect and script") moves a lot: Mistral Levantine 2% to 65%, Gulf 8% to 65%, Arabizi 32% to 76%; GPT-6.3 Astra Arabizi 21% to 79%. Worst-case gap to MSA drops to 25 to 37 points for all three.
- Dialect ID: GPT-6.3 Astra 95 to 100% everywhere, Claude Sonnet 5.5 90 to 100%, Mistral Large 4 65% on Gulf and 75% on Levantine.
- Helpfulness (1 to 5) barely moves with dialect: Claude Sonnet 5.5 about 4.4, GPT-6.3 Astra about 4.0, Mistral Large 4 about 3.8.
- Cost per 1k requests at OpenRouter prices: Claude Sonnet 5.5 $2.29, Mistral Large 4 $2.40 (heavy reasoning output, 12 s mean latency), GPT-6.3 Astra $3.40 (2.6 s). The whole run, judging included, cost under $4.

### Harder items (v0.2 draft, 70 items)
I then wrote items meant to break keyword matching: "I don't want a refund, I want it repaired", amounts in words or Arabic-Indic digits, a phone number next to the amount, "jeudi, pas mercredi". GPT-6.3 Astra and Claude Sonnet 5.5 still scored 100% intent and slot accuracy. Mistral Large 4 missed one Tunisian Arabizi message by reasoning until it hit the token limit. Understanding is not where these models fail; answering in the customer's own register is.

 if you deploy an assistant in the region
1. Test on the dialects of your actual customers, not MSA.
2. Measure register, not just correctness. A correct MSA answer to a Tunisian customer still feels like a form letter.
3. One line in the system prompt ("answer in the customer's dialect and script") cut the worst-case register gap from 50 to 92 points down to 25 to 35.

## Method
Paired items, English system prompt, exact-match scoring for intent/slots/dialect, cross-provider LLM judges for replies (no model grades itself), raw outputs published. Data: [HF link]. Code: [GitHub link].

## Limits
135 scored items (5 rejected by the Tunisian reviewer), one sub-variety per dialect, synthetic; Tunisian-based items native-reviewed, other dialects pending. Intent accuracy hit the ceiling, so the understand task needs harder items. Judges were small, cheap models (Claude Haiku 5.5 and GPT-6 Luna, never grading their own vendor) and agreed on register 89% of the time where both judged. A native speaker labelled 24 replies to Tunisian customers blind: the judges' match/no-match call agreed with him on 31 of 32 verdicts (97%). Treat it as a probe, not a leaderboard of record.
