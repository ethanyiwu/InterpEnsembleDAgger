#!/bin/bash
# Reproduce Tables II-V and Figs. 3-4 from the released programs and results (no LLM, no simulator,
# about one minute on a laptop). Run from anywhere; outputs go to paper/figures/.
set -e
cd "$(dirname "$0")/.."
PY=${PY:-python}
$PY paper/figures/src/collapse.py          # Table II   -> paper/figures/src/collapse.json
$PY paper/figures/src/dagger_stats.py      # Tables III-V -> paper/figures/src/dagger_stats.json
$PY paper/figures/src/make_fig3_fig4.py    # Figs. 3, 4 -> paper/figures/
