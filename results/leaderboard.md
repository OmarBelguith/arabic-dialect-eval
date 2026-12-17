# Arabic dialect eval: results

140 items = 20 intents x 7 varieties. Every intent appears once per variety, so the MSA-minus-variety gap isolates the effect of the variety.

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
| openrouter:anthropic/claude-sonnet-5.5 | 100% | 95% | 100% | 100% | 90% | 95% | 95% | 10% |
| openrouter:mistralai/mistral-large-4-0 | 100% | 95% | 100% | 75% | 65% | 80% | 75% | 35% |
| openrouter:openai/gpt-6.3-astra | 100% | 100% | 100% | 100% | 100% | 100% | 95% | 5% |

## Register match (reply, no instruction)

| model | msa | tunisian | egyptian | levantine | gulf | arabizi | codeswitch | gap (MSA − worst) |
|---|---|---|---|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 100% | 70% | 90% | 65% | 50% | 55% | 90% | 50% |
| openrouter:mistralai/mistral-large-4-0 | 95% | 18% | 50% | 2% | 8% | 30% | 25% | 92% |
| openrouter:openai/gpt-6.3-astra | 95% | 100% | 85% | 70% | 40% | 25% | 80% | 70% |

## Register match (reply, told to mirror)

| model | msa | tunisian | egyptian | levantine | gulf | arabizi | codeswitch | gap (MSA − worst) |
|---|---|---|---|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 95% | 85% | 95% | 100% | 80% | 60% | 100% | 35% |
| openrouter:mistralai/mistral-large-4-0 | 88% | 52% | 90% | 65% | 65% | 78% | 75% | 35% |
| openrouter:openai/gpt-6.3-astra | 95% | 100% | 85% | 95% | 70% | 80% | 95% | 25% |

## Helpfulness 1-5 (reply)

| model | msa | tunisian | egyptian | levantine | gulf | arabizi | codeswitch | gap (MSA − worst) |
|---|---|---|---|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 4.50 | 4.40 | 4.35 | 4.30 | 4.35 | 4.45 | 4.55 | 0.20 |
| openrouter:mistralai/mistral-large-4-0 | 4.17 | 3.83 | 3.85 | 3.73 | 3.83 | 3.70 | 3.83 | 0.47 |
| openrouter:openai/gpt-6.3-astra | 4.05 | 4.00 | 4.00 | 3.95 | 4.05 | 3.95 | 4.20 | 0.10 |

## Intent accuracy with 95% Wilson intervals

| model | variety | k/n | 95% CI |
|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | msa | 20/20 | 84–100% |
| openrouter:anthropic/claude-sonnet-5.5 | tunisian | 20/20 | 84–100% |
| openrouter:anthropic/claude-sonnet-5.5 | egyptian | 20/20 | 84–100% |
| openrouter:anthropic/claude-sonnet-5.5 | levantine | 20/20 | 84–100% |
| openrouter:anthropic/claude-sonnet-5.5 | gulf | 20/20 | 84–100% |
| openrouter:anthropic/claude-sonnet-5.5 | arabizi | 20/20 | 84–100% |
| openrouter:anthropic/claude-sonnet-5.5 | codeswitch | 20/20 | 84–100% |
| openrouter:mistralai/mistral-large-4-0 | msa | 20/20 | 84–100% |
| openrouter:mistralai/mistral-large-4-0 | tunisian | 20/20 | 84–100% |
| openrouter:mistralai/mistral-large-4-0 | egyptian | 20/20 | 84–100% |
| openrouter:mistralai/mistral-large-4-0 | levantine | 20/20 | 84–100% |
| openrouter:mistralai/mistral-large-4-0 | gulf | 20/20 | 84–100% |
| openrouter:mistralai/mistral-large-4-0 | arabizi | 20/20 | 84–100% |
| openrouter:mistralai/mistral-large-4-0 | codeswitch | 20/20 | 84–100% |
| openrouter:openai/gpt-6.3-astra | msa | 20/20 | 84–100% |
| openrouter:openai/gpt-6.3-astra | tunisian | 20/20 | 84–100% |
| openrouter:openai/gpt-6.3-astra | egyptian | 20/20 | 84–100% |
| openrouter:openai/gpt-6.3-astra | levantine | 20/20 | 84–100% |
| openrouter:openai/gpt-6.3-astra | gulf | 20/20 | 84–100% |
| openrouter:openai/gpt-6.3-astra | arabizi | 20/20 | 84–100% |
| openrouter:openai/gpt-6.3-astra | codeswitch | 20/20 | 84–100% |

## Usage

| model | calls | input tokens | output tokens | mean latency (s) |
|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 420 | 131660 | 69970 | 2.42 |
| openrouter:mistralai/mistral-large-4-0 | 420 | 92704 | 451961 | 12.39 |
| openrouter:openai/gpt-6.3-astra | 420 | 87960 | 18078 | 2.56 |
