#!/bin/zsh
# Full R1 live run: 8 scenarios x 50 runs on each model, one model at a time (the cap is checked between models).
cd "$(dirname "$0")"
source ./env.sh  # your own file that exports OPENAI_API_KEY (not in this repo; the original run sourced a private env.sh kept outside the study folder)
unset ANTHROPIC_API_KEY
for m in gpt-6-luna gpt-4o-mini-2024-07-18 gpt-6.2-sol; do
  .venv/bin/python -B harness.py live --model $m --repeat 50 --jobs 6 --tag full-$m
done
.venv/bin/python -B harness.py analyze > /dev/null
echo "R1 full run finished"
