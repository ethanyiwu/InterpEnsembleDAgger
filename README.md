# InterpEnsembleDAgger

Code and data for **InterpEnsembleDAgger: Interactive Deployment of Code-as-Policy Robots under Ambiguous Instructions**.

An LLM-written robot program silently commits to one interpretation of an instruction ("the left plate": the robot's left or the camera's?). Programs sampled from the same LLM usually share that interpretation, so an ensemble of them rarely disagrees where it matters. InterpEnsembleDAgger asks the LLM to list the distinct interpretations of the instruction, writes one program per interpretation, adds them to an EnsembleDAgger ensemble, and queries the expert only on scenes where the members' plans differ.

![Methods](paper/figures/fig2_method_ladder.png)

Failures per 100 deployment scenes, GPT-6.1 programs (mean over 3 stream orders; 95% CIs and query rates in `paper/figures/src/dagger_stats.json`):

| Setting | Naive DAgger | EnsembleDAgger | AskFirst | InterpEnsembleDAgger |
|---|---|---|---|---|
| LIBERO-Spatial | 4.4 | 0.6 | 0.8 | **0.3** |
| LIBERO-10 | 16.4 | 1.4 | 1.0 | **0.8** |
| LIBERO-90 | 18.8 | 2.4 | 1.9 | **0.1** |
| LIBERO-Spatial × PRO | 0.1 | **0.0** | 0.1 | **0.0** |
| LIBERO-10 × PRO | 24.4 | 1.0 | 1.0 | **0.9** |
| LIBERO-Object | 9.4 | 0.8 | 1.2 | **0.2** |
| CaP tabletop | 8.3 | 1.0 | 0.5 | **0.0** |

## Reproduce the tables and figures (no LLM, no simulator)

Programs are judged by replaying them on recorded scenes, which needs only NumPy. Every program the LLMs wrote and every deployment run is in this repository, so the paper's numbers can be recomputed in about a minute:

```sh
uv venv && uv pip install numpy matplotlib pytest     # or: pip install numpy matplotlib pytest
scripts/reproduce.sh                                   # Tables II-V, Figs. 3-4
python -m pytest tests -q                              # checks the numbers against the paper
```

| Output | Script |
|---|---|
| Table II (sampled programs agree with P) | `paper/figures/src/collapse.py` → `collapse.json` |
| Tables III–V (failures, queries, 95% CIs, paired tests) | `paper/figures/src/dagger_stats.py` → `dagger_stats.json` |
| Figs. 3, 4 | `paper/figures/src/make_fig3_fig4.py` |
| Fig. 2 | `paper/figures/src/render_fig2.sh` (needs headless Chrome) |
| Fig. 1 | `icd/rollout.py --video` on LIBERO-90 scene `N65_original_027`, then `paper/figures/src/make_fig1.py` (needs LIBERO) |

## Repository layout

```
icd/                 replay robot, program generation, interpretation programs, deployment loop
  replay.py            runs a program on a recorded scene without physics, logs its primitive calls
  gen_programs.py      P, P_assert, 5 sampled programs, 5 rewrites of P
  gen_interpretations.py  interpretation list + one program per interpretation
  dagger_real.py       Naive DAgger, EnsembleDAgger, AskFirst, InterpEnsembleDAgger (Algorithm 1)
  generate.py          LLM calls (codex CLI for GPT models, Claude Code CLI for Claude models)
  sim.py, scenes.py, record_*.py, rollout.py   LIBERO / LIBERO-PRO scene recording and rollouts
scenegen/            generated LIBERO-Spatial test scenes (relocated, duplicated, near-tie)
taskgen/             LIBERO-90 rank tasks, LIBERO-Object and CaP tabletop preference tasks
captable/            Code as Policies tabletop simulator: scene recording, trace rendering
capx/                CaP-X Robosuite pilot (Supplementary C)
data/<llm>/<setting>/   scenes.jsonl + programs/ (llm = gpt | claude)
results/<llm>/<setting>/ results.jsonl + synthesized (synth/) and repaired (repairs/) programs
results/capx_pilot/  CaP-X pilot prompts, programs and per-seed results
paper/figures/       figures and the scripts that make them
scripts/             reproduce.sh, run_dagger.sh, generate_programs.sh, copy_second_user.py
tests/               test_reproduce.py
```

## Data

| Setting (`data/*/`) | Tasks | Val / test scenes | Source |
|---|---|---|---|
| `libero_spatial` | 0, 1, 2, 6, 8 | 250 / 900 | LIBERO-Spatial originals (val) + generated test scenes (`scenegen`) |
| `libero_10` | 0, 1, 4, 6, 7 | 125 / 375 | LIBERO-10 originals + LIBERO-PRO swaps (`icd/record_long.py`) |
| `libero_90` | 12–17, 60, 63–68 | 325 / 1365 | LIBERO-90 originals + generated scenes (`taskgen.libero90`) |
| `libero_spatial_pro` | as `libero_spatial` | 250 / 973 | LIBERO-PRO perturbations (`icd/record_pro.py`) |
| `libero_10_pro` | as `libero_10` | 125 / 780 | LIBERO-PRO perturbations (`icd/record_pro.py`) |
| `libero_object` | 0–10 | 275 / 1155 | LIBERO-Object initial states, two users per instruction (`taskgen.libero_object`) |
| `cap_tabletop` | 0–12 | 325 / 1195 | CaP tabletop simulator, two users per instruction (`captable/record.py`, `taskgen.captable`) |

Each line of `scenes.jsonl` is one scene: `scene_id`, `task`, `split` (`val` or `test`), `instruction`, every object's settled position and bounding box, and `correct`, the correct sequence of primitive calls. In the preference settings the two users of an instruction are consecutive tasks (0/1, 2/3, …) with the same scenes and different `correct` actions.

`programs/manifest.jsonl` lists every program with its `role` (`P`, `P_assert`, `candidate`), `prompt` (`P`, `independent`, `rewrite`, `interpretation`), example scene, model and CLI version; each program's prompt is saved next to it as `*_prompt.md`, and the interpretation list as `t<task>/readings.json`. The × PRO settings use the programs of their base settings, and in the preference settings the second user's programs are copies of the first user's (same prompt).

Each line of `results.jsonl` is one (method, task, stream order): `failures`, `expert_calls` (queries), `llm_program_calls` (repairs or synthesized programs), `n_stream` (deployment scenes), `held_error` (error of the final learner on the held-out 30% of test scenes) and `final` (the final learner). Methods: `naive` = Naive DAgger, `ensemble` = EnsembleDAgger, `ask_first` = AskFirst, `ens_interp` = InterpEnsembleDAgger.

## Rerun the experiments

LLM calls go through command-line agents: models named `gpt-*` through the [codex CLI](https://github.com/openai/codex), models named `claude-*` through Claude Code (`claude -p`, all tools disabled). In the paper, GPT-6.1 (`gpt-6.1-sol`) wrote the programs and GPT-6.2 (`gpt-6.2-sol`) the repairs and synthesized programs; in the Claude runs, Claude Opus 5.5 (`claude-opus-5-5`) wrote all of them.

```sh
scripts/run_dagger.sh gpt          # deployment comparison on the released programs -> results_rerun/
scripts/generate_programs.sh data/gpt/libero_90 12,13,14,15,16,17,60,63,64,65,66,67,68   # new programs
```

Repairs and synthesized programs are new LLM samples, so a rerun gives close but not identical numbers. Without an LLM, `python icd/dagger_real.py --exp data/gpt/<setting> --no-synth --fail-feedback --out <dir>` runs the ensemble methods selecting only from the existing pool.

Recording scenes needs the simulators, placed under `third_party/` (ignored by git):

- `third_party/LIBERO`: [LIBERO](https://github.com/Lifelong-Robot-Learning/LIBERO), for LIBERO-Spatial, LIBERO-10, LIBERO-90 and LIBERO-Object.
- `third_party/LIBERO-PRO`: the LIBERO-PRO fork with its perturbed suites (run with `ICD_LIBERO=pro`); `third_party/LIBERO-PRO-hf`: the `libero_10_swap` initial states from the Hugging Face dataset `zhouxueyang/LIBERO-Pro`.
- `third_party/cap_tabletop`: the PyBullet tabletop simulator released with [Code as Policies](https://code-as-policies.github.io), with its own virtual environment.
- `third_party/capx`: a [CaP-X](https://proceedings.mlr.press/v306/fu26u.html) checkout, for the pilot only.

## Compute

Replay and statistics run on a laptop CPU; running all members of a pool on one scene takes under 2 ms. The released GPT runs used 652 program-generation calls and 1,992 repair or synthesis calls during deployment; the Claude runs used 682 and 1,507 (per-call token counts for part of the Claude runs are in `results/claude/usage.jsonl`).

## License

MIT (see `LICENSE`). Scenes are derived from LIBERO, LIBERO-PRO and the Code as Policies simulator under their own licenses.
