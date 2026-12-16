# Why this kit: what existing Arabic benchmarks do not cover (checked 16 Dec 2026)

| Benchmark | Varieties | Arabizi / code-switch | Task type | Frontier API models |
|---|---|---|---|---|
| AraDiCE (COLING 2025) | Egyptian, Levantine, Gulf | no | MCQ + cultural, translated | partly |
| DialectalArabicMMLU (2025) | Syrian, Egyptian, Emirati, Saudi, Moroccan | no | MCQ knowledge, log-likelihood | no (open 1B–13B only) |
| TounsiBench (EMNLP 2025) | Tunisian | no (listed as limitation) | instruction following | partly (Elo, GPT-4o judge) |
| "How well do LLMs understand Tunisian?" (2025) | Tunisian | Tunizi only | transliteration, translation, sentiment, 100 items | yes |
| Arabizi vs LLMs (2025) | Lebanese, Egyptian, Algerian | Arabizi | translation | yes |
| Right Answer, Wrong Register (Dec 2026) | Moroccan Darija | both | QA, 60 items | 2 models, self-judged |

Gaps this kit fills:

1. **Paired design.** The same request in 7 varieties with identical meaning and slot values. The drop from MSA to each variety is a direct "dialect gap". The Darija register paper names the missing same-meaning baseline as its main limitation.
2. **Tunisian + the other four big dialects + Arabizi + code-switching in one set.** No public set found that covers Maghrebi and Mashriqi dialects together with Arabizi and FR/EN mixing.
3. **Production tasks, not trivia.** Intent routing, slot extraction, dialect ID, and the customer reply, i.e. what an assistant deployed in the region has to do.
4. **Register fidelity as a first-class metric**, measured with and without an instruction to mirror the customer.
5. **Frontier APIs side by side** (OpenAI, Anthropic, Mistral) with cross-judging, so no model grades its own replies.

Sources: aclanthology.org/2025.coling-main.283 ; arxiv.org/abs/2510.27543 ; TounsiBench (EMNLP 2025) ; arxiv.org/abs/2511.16683 ; arxiv.org/abs/2502.20973 ; arxiv.org/abs/2612.15506
