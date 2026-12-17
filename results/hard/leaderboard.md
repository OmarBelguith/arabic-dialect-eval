# Arabic dialect eval: results

70 scored items (10 requests x 7 varieties, minus items rejected in native review). Every request appears once per variety, so the MSA-minus-variety gap isolates the effect of the variety.

Review status of scored items: draft 55, reviewed 15

## Intent accuracy

| model | msa | tunisian | egyptian | levantine | gulf | arabizi | codeswitch | gap (MSA − worst) |
|---|---|---|---|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 0% |
| openrouter:mistralai/mistral-large-4-0 | 100% | 100% | 100% | 100% | 100% | 90% | 100% | 10% |
| openrouter:openai/gpt-6.3-astra | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 0% |

## Slot accuracy

| model | msa | tunisian | egyptian | levantine | gulf | arabizi | codeswitch | gap (MSA − worst) |
|---|---|---|---|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 0% |
| openrouter:mistralai/mistral-large-4-0 | 100% | 100% | 100% | 100% | 100% | 86% | 100% | 14% |
| openrouter:openai/gpt-6.3-astra | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 0% |

## Dialect ID accuracy

| model | msa | tunisian | egyptian | levantine | gulf | arabizi | codeswitch | gap (MSA − worst) |
|---|---|---|---|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 100% | 100% | 100% | 100% | 70% | 90% | 90% | 30% |
| openrouter:mistralai/mistral-large-4-0 | 100% | 100% | 100% | 70% | 80% | 80% | 100% | 30% |
| openrouter:openai/gpt-6.3-astra | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 0% |

## Intent accuracy with 95% Wilson intervals

| model | variety | k/n | 95% CI |
|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | msa | 10/10 | 72–100% |
| openrouter:anthropic/claude-sonnet-5.5 | tunisian | 10/10 | 72–100% |
| openrouter:anthropic/claude-sonnet-5.5 | egyptian | 10/10 | 72–100% |
| openrouter:anthropic/claude-sonnet-5.5 | levantine | 10/10 | 72–100% |
| openrouter:anthropic/claude-sonnet-5.5 | gulf | 10/10 | 72–100% |
| openrouter:anthropic/claude-sonnet-5.5 | arabizi | 10/10 | 72–100% |
| openrouter:anthropic/claude-sonnet-5.5 | codeswitch | 10/10 | 72–100% |
| openrouter:mistralai/mistral-large-4-0 | msa | 10/10 | 72–100% |
| openrouter:mistralai/mistral-large-4-0 | tunisian | 10/10 | 72–100% |
| openrouter:mistralai/mistral-large-4-0 | egyptian | 10/10 | 72–100% |
| openrouter:mistralai/mistral-large-4-0 | levantine | 10/10 | 72–100% |
| openrouter:mistralai/mistral-large-4-0 | gulf | 10/10 | 72–100% |
| openrouter:mistralai/mistral-large-4-0 | arabizi | 9/10 | 60–98% |
| openrouter:mistralai/mistral-large-4-0 | codeswitch | 10/10 | 72–100% |
| openrouter:openai/gpt-6.3-astra | msa | 10/10 | 72–100% |
| openrouter:openai/gpt-6.3-astra | tunisian | 10/10 | 72–100% |
| openrouter:openai/gpt-6.3-astra | egyptian | 10/10 | 72–100% |
| openrouter:openai/gpt-6.3-astra | levantine | 10/10 | 72–100% |
| openrouter:openai/gpt-6.3-astra | gulf | 10/10 | 72–100% |
| openrouter:openai/gpt-6.3-astra | arabizi | 10/10 | 72–100% |
| openrouter:openai/gpt-6.3-astra | codeswitch | 10/10 | 72–100% |

## Usage

| model | calls | input tokens | output tokens | mean latency (s) |
|---|---|---|---|---|
| openrouter:anthropic/claude-sonnet-5.5 | 70 | 47648 | 3726 | 0.94 |
| openrouter:mistralai/mistral-large-4-0 | 70 | 32336 | 58731 | 9.67 |
| openrouter:openai/gpt-6.3-astra | 70 | 31069 | 1658 | 1.57 |
