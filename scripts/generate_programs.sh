#!/bin/bash
# Write the program pool of one setting from its scenes.jsonl: P, P_assert, 5 sampled programs,
# 5 rewrites of P (gen_programs.py), then the interpretation list and one program per interpretation
# (gen_interpretations.py).
#
#   scripts/generate_programs.sh <experiment dir with scenes.jsonl> <tasks, e.g. 0,1,2,6,8> [model]
#
# In the paper, the x PRO settings reuse the programs of LIBERO-Spatial and LIBERO-10, and in
# LIBERO-Object and the CaP tabletop the second user of an instruction (odd task) reuses the programs
# of the first (even task): same instruction and example scene, so the same prompt. Generate the even
# tasks and copy them with scripts/copy_second_user.py.
set -e
EXP=$(realpath "${1:?experiment dir}")
TASKS=${2:?tasks}
MODEL=${3:-gpt-6.1-sol}
PY=${PY:-python}
cd "$(dirname "$0")/../icd"
$PY gen_programs.py --exp "$EXP" --tasks "$TASKS" --model "$MODEL"
$PY gen_interpretations.py --exp "$EXP" --tasks "$TASKS" --model "$MODEL"
