#!/bin/bash
# Rerun the deployment comparison (Tables III and IV) on the released programs. This calls an LLM for
# every repair and synthesized program, so results differ slightly from the released ones.
#
#   scripts/run_dagger.sh gpt      # GPT programs, repairs and synthesis by gpt-6.2-sol (codex CLI)
#   scripts/run_dagger.sh claude   # Claude programs, repairs and synthesis by claude-opus-5-5 (Claude Code CLI)
#
# Writes results_rerun/<llm>/<setting>/results.jsonl; --resume makes it safe to restart.
set -e
LLM=${1:?usage: run_dagger.sh gpt|claude}
case $LLM in
  gpt) MODEL=gpt-6.2-sol ;;
  claude) MODEL=claude-opus-5-5 ;;
  *) echo "unknown LLM $LLM"; exit 1 ;;
esac
ROOT=$(cd "$(dirname "$0")/.." && pwd)
PY=${PY:-python}
cd "$ROOT/icd"
for s in libero_spatial libero_10 libero_90 libero_spatial_pro libero_10_pro libero_object cap_tabletop; do
  $PY dagger_real.py --exp "$ROOT/data/$LLM/$s" --model $MODEL --methods naive,ensemble,ens_interp,ask_first \
      --fail-feedback --workers ${WORKERS:-4} --resume --out "$ROOT/results_rerun/$LLM/$s"
done
