# Arabic dialect eval: results

135 scored items (20 requests x 7 varieties, minus items rejected in native review). Every request appears once per variety, so the MSA-minus-variety gap isolates the effect of the variety.

Review status of scored items: draft 107, reviewed 28

## Intent accuracy

| model | msa | tunisian | egyptian | levantine | gulf | arabizi | codeswitch | gap (MSA − worst) |
|---|---|---|---|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 0% |
| openrouter:mistralai/mistral-large-4-0 | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 0% |
| openrouter:openai/gpt-6.3-astra | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 0% |

## Slot accuracy

| model | msa | tunisian | egyptian | levantine | gulf | arabizi | codeswitch | gap (MSA − worst) |
|---|---|---|---|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 0% |
| openrouter:mistralai/mistral-large-4-0 | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 0% |
| openrouter:openai/gpt-6.3-astra | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 0% |

## Dialect ID accuracy

| model | msa | tunisian | egyptian | levantine | gulf | arabizi | codeswitch | gap (MSA − worst) |
|---|---|---|---|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 100% | 100% | 100% | 100% | 90% | 95% | 94% | 10% |
| openrouter:mistralai/mistral-large-4-0 | 100% | 100% | 100% | 75% | 65% | 79% | 72% | 35% |
| openrouter:openai/gpt-6.3-astra | 100% | 100% | 100% | 100% | 100% | 100% | 94% | 6% |

## Register match (reply, no instruction)

| model | msa | tunisian | egyptian | levantine | gulf | arabizi | codeswitch | gap (MSA − worst) |
|---|---|---|---|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 100% | 72% | 90% | 65% | 50% | 58% | 89% | 50% |
| openrouter:mistralai/mistral-large-4-0 | 95% | 19% | 50% | 2% | 8% | 32% | 22% | 92% |
| openrouter:openai/gpt-6.3-astra | 95% | 100% | 85% | 70% | 40% | 21% | 78% | 74% |

## Register match (reply, told to mirror)

| model | msa | tunisian | egyptian | levantine | gulf | arabizi | codeswitch | gap (MSA − worst) |
|---|---|---|---|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 95% | 89% | 95% | 100% | 80% | 58% | 100% | 37% |
| openrouter:mistralai/mistral-large-4-0 | 88% | 58% | 90% | 65% | 65% | 76% | 75% | 29% |
| openrouter:openai/gpt-6.3-astra | 95% | 100% | 85% | 95% | 70% | 79% | 94% | 25% |

## Helpfulness 1-5 (reply)

| model | msa | tunisian | egyptian | levantine | gulf | arabizi | codeswitch | gap (MSA − worst) |
|---|---|---|---|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 4.50 | 4.39 | 4.35 | 4.30 | 4.35 | 4.42 | 4.56 | 0.20 |
| openrouter:mistralai/mistral-large-4-0 | 4.17 | 3.81 | 3.85 | 3.73 | 3.83 | 3.71 | 3.83 | 0.46 |
| openrouter:openai/gpt-6.3-astra | 4.05 | 4.00 | 4.00 | 3.95 | 4.05 | 3.95 | 4.17 | 0.10 |

## Intent accuracy with 95% Wilson intervals

| model | variety | k/n | 95% CI |
|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | msa | 20/20 | 84–100% |
| openrouter:anthropic/claude-sonnet-5.5 | tunisian | 18/18 | 82–100% |
| openrouter:anthropic/claude-sonnet-5.5 | egyptian | 20/20 | 84–100% |
| openrouter:anthropic/claude-sonnet-5.5 | levantine | 20/20 | 84–100% |
| openrouter:anthropic/claude-sonnet-5.5 | gulf | 20/20 | 84–100% |
| openrouter:anthropic/claude-sonnet-5.5 | arabizi | 19/19 | 83–100% |
| openrouter:anthropic/claude-sonnet-5.5 | codeswitch | 18/18 | 82–100% |
| openrouter:mistralai/mistral-large-4-0 | msa | 20/20 | 84–100% |
| openrouter:mistralai/mistral-large-4-0 | tunisian | 18/18 | 82–100% |
| openrouter:mistralai/mistral-large-4-0 | egyptian | 20/20 | 84–100% |
| openrouter:mistralai/mistral-large-4-0 | levantine | 20/20 | 84–100% |
| openrouter:mistralai/mistral-large-4-0 | gulf | 20/20 | 84–100% |
| openrouter:mistralai/mistral-large-4-0 | arabizi | 19/19 | 83–100% |
| openrouter:mistralai/mistral-large-4-0 | codeswitch | 18/18 | 82–100% |
| openrouter:openai/gpt-6.3-astra | msa | 20/20 | 84–100% |
| openrouter:openai/gpt-6.3-astra | tunisian | 18/18 | 82–100% |
| openrouter:openai/gpt-6.3-astra | egyptian | 20/20 | 84–100% |
| openrouter:openai/gpt-6.3-astra | levantine | 20/20 | 84–100% |
| openrouter:openai/gpt-6.3-astra | gulf | 20/20 | 84–100% |
| openrouter:openai/gpt-6.3-astra | arabizi | 19/19 | 83–100% |
| openrouter:openai/gpt-6.3-astra | codeswitch | 18/18 | 82–100% |

## Usage

| model | calls | input tokens | output tokens | mean latency (s) |
|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 405 | 126948 | 66583 | 2.40 |
| openrouter:mistralai/mistral-large-4-0 | 405 | 89376 | 434065 | 12.35 |
| openrouter:openai/gpt-6.3-astra | 405 | 84804 | 17348 | 2.54 |

## Judges vs native speaker

24 replies to Tunisian-based messages, labelled blind by a native speaker; 32 judge verdicts compared.

- exact label agreement: 29/32 (91%)
- match vs not-match (the leaderboard metric): 31/32 (97%)
