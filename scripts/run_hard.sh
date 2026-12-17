#!/usr/bin/env bash
# Understand-only run of the hard split on the three v0.1 models.
# Hard stop at $0.70 of spend recorded in results/hard (about 210 calls).
# OpenRouter new accounts allow 20 requests/minute per model, hence --rpm 15.
set -euo pipefail
cd "$(dirname "$0")/.."
python -m arabeval run --tasks understand --effort low --rpm 15 --max-usd "${MAX_USD:-0.70}" \
  --data data/items_hard.jsonl --out results/hard \
  --model openrouter:openai/gpt-6.3-astra \
  --model openrouter:anthropic/claude-sonnet-5.5 \
  --model openrouter:mistralai/mistral-large-4-0
python -m arabeval report --data data/items_hard.jsonl --out results/hard
