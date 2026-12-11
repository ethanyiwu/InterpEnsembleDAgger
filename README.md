<div align="center">

# InterpEnsembleDAgger

**Interactive deployment of code-as-policy robots under ambiguous instructions**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml) [![Reproduce](https://img.shields.io/badge/reproduce-~1%20min%2C%20CPU%20only-brightgreen.svg)](#quick-start)

</div>

![A program and its interpretation program on LIBERO-10](paper/figures/fig1_l10_t4_filmstrip.png)

<sub>**"Put the white mug on the left plate and the yellow and white mug on the right plate."** LIBERO means left and right as seen by its camera, which faces the robot. The LLM-written program *P* (top) uses the robot's own left: both mugs land on the wrong plates, and the robot finishes without any error. All ten other programs sampled from the LLM make exactly the same choices on all 75 test scenes, so an ensemble of them never notices. The program written for the interpretation "left as seen by an observer facing the robot" (bottom) is correct on all 75.</sub>

## The idea

An instruction never fully determines a robot program: "the left plate" leaves open whose left, and "the dairy products" leaves open whether pudding counts. A program written by an LLM picks one **interpretation** without saying so, and then fails silently on every scene where the interpretations lead to different actions.

EnsembleDAgger would query an expert when an ensemble of policies disagrees. But programs sampled from the same LLM **collapse onto the same interpretation**: averaged over our 36 instructions, 88% of them make exactly the same decision as the deployed program on every test scene. So the ensemble stays quiet on exactly the scenes that matter.

InterpEnsembleDAgger builds the disagreement in:

1. **List interpretations.** Before deployment, the LLM lists the distinct ways the instruction could be read (at most six).
2. **One program per interpretation.** The LLM writes a program for each interpretation, and these join the sampled programs in the ensemble.
3. **Ask where they diverge.** On every deployment scene, all members are run without moving the robot (under 2 ms). If their plans differ, the robot asks the expert; the answer removes the wrong members. Otherwise the robot acts.

<p align="center"><img src="paper/figures/fig2_method_ladder.png" width="92%" alt="The four compared methods"></p>

## Results

Failures / expert queries per 100 deployment scenes, with GPT-6.1 writing the programs. Mean over 3 stream orders. **Lower is better** on both.

| Setting | Ambiguity | Naive DAgger<br><sub>fail, then repair</sub> | EnsembleDAgger | AskFirst<br><sub>clarify once, up front</sub> | **InterpEnsembleDAgger** |
|---|---|:-:|:-:|:-:|:-:|
| LIBERO-Spatial | spatial relations | 4.4 / 0 | 0.6 / 0.8 | 0.8 / 0.8 | **0.3** / 1.7 |
| LIBERO-10 | left / right | 16.4 / 0 | 1.4 / 0.4 | 1.0 / 2.3 | **0.8** / 1.2 |
| LIBERO-90 | front / back, left / right | 18.8 / 0 | 2.4 / 0.6 | 1.9 / 1.6 | **0.1** / 1.9 |
| LIBERO-Spatial × PRO | none (control) | 0.1 / 0 | **0.0** / 0.2 | 0.1 / 0.7 | **0.0** / 1.0 |
| LIBERO-10 × PRO | left / right | 24.4 / 0 | 1.0 / 0.5 | 1.0 / 1.2 | **0.9** / 0.8 |
| LIBERO-Object | user preferences | 9.4 / 0 | 0.8 / 0.5 | 1.2 / 1.4 | **0.2** / 1.5 |
| CaP tabletop | colour words, "closest" | 8.3 / 0 | 1.0 / 0.4 | 0.5 / 1.6 | **0.0** / 2.4 |

- Fewest failures in every setting, at one to two queries per 100 scenes.
- Pooled over tasks, the reduction is significant against all three baselines (paired sign-flip test, Holm-corrected *p* < 10⁻⁴).
- The ordering holds when **Claude Opus 5.5** writes and repairs every program instead (all three comparisons significant, *p* ≤ 0.016).

<p align="center"><img src="paper/figures/fig3_failures_vs_queries.png" width="85%" alt="Failures vs expert queries"></p>

## Quick start

Programs are judged by replaying them on recorded scenes, which needs only NumPy. Every program the LLMs wrote and every deployment run is in this repository, so all tables and figures can be recomputed **without an LLM or a simulator**:

```sh
git clone https://github.com/ethanyiwu/InterpEnsembleDAgger.git && cd InterpEnsembleDAgger
pip install numpy matplotlib pytest

scripts/reproduce.sh        # Tables II-V and Figs. 3-4, about one minute
python -m pytest tests -q   # checks the numbers against the paper
```

| Output | Script | Result file |
|---|---|---|
| Table II: sampled programs agree with *P* | `paper/figures/src/collapse.py` | `collapse.json` |
| Tables III–V: failures, queries, 95% CIs, paired tests | `paper/figures/src/dagger_stats.py` | `dagger_stats.json` |
| Figs. 3 and 4 | `paper/figures/src/make_fig3_fig4.py` | `paper/figures/` |

To try the deployment loop itself without an LLM, run the ensemble methods choosing only from the released program pool:

```sh
python icd/dagger_real.py --exp data/gpt/libero_90 --methods ensemble,ens_interp --no-synth --fail-feedback --out /tmp/demo
```

## Repository

```
icd/                              the method
  dagger_real.py                  Naive DAgger, EnsembleDAgger, AskFirst, InterpEnsembleDAgger (Algorithm 1)
  gen_interpretations.py          interpretation list + one program per interpretation
  gen_programs.py                 P, 5 sampled programs, 5 rewrites of P
  replay.py                       runs a program on a recorded scene without physics
  generate.py                     LLM calls (codex CLI for gpt-*, Claude Code for claude-*)
  record_*.py, rollout.py         LIBERO / LIBERO-PRO scene recording and rollouts (with sim.py, scenes.py)
scenegen/, taskgen/               test-scene and task generators
captable/, capx/                  Code as Policies tabletop recording; CaP-X Robosuite pilot
data/{gpt,claude}/<setting>/      scenes.jsonl + every generated program
results/{gpt,claude}/<setting>/   results.jsonl + every repaired and synthesized program
paper/figures/                    figures and the scripts that make them
scripts/                          reproduce.sh, run_dagger.sh, generate_programs.sh
tests/                            test_reproduce.py
```

<details>
<summary><b>Settings and data format</b></summary>

<br>

| Setting (`data/*/`) | Tasks | Val / test scenes | Scenes from |
|---|---|:-:|---|
| `libero_spatial` | 0, 1, 2, 6, 8 | 250 / 900 | LIBERO-Spatial originals + generated scenes (`scenegen`) |
| `libero_10` | 0, 1, 4, 6, 7 | 125 / 375 | LIBERO-10 originals + LIBERO-PRO swaps (`icd/record_long.py`) |
| `libero_90` | 12–17, 60, 63–68 | 325 / 1365 | LIBERO-90 originals + generated scenes (`taskgen.libero90`) |
| `libero_spatial_pro` | as `libero_spatial` | 250 / 973 | LIBERO-PRO perturbations (`icd/record_pro.py`) |
| `libero_10_pro` | as `libero_10` | 125 / 780 | LIBERO-PRO perturbations (`icd/record_pro.py`) |
| `libero_object` | 0–10 | 275 / 1155 | LIBERO-Object initial states, two users per instruction (`taskgen.libero_object`) |
| `cap_tabletop` | 0–12 | 325 / 1195 | CaP tabletop simulator, two users per instruction (`captable/record.py`, `taskgen.captable`) |

**`scenes.jsonl`**: one scene per line, with `scene_id`, `task`, `split` (`val` or `test`), `instruction`, every object's settled position and bounding box, and `correct`, the correct sequence of primitive calls. In the preference settings, the two users of an instruction are consecutive tasks (0/1, 2/3, …) with the same scenes and different `correct` actions.

**`programs/`**: `manifest.jsonl` lists every program with its `role` (`P`, `P_assert`, `candidate`), `prompt` (`P`, `independent`, `rewrite`, `interpretation`), example scene, model and CLI version. Each program's prompt is saved next to it as `*_prompt.md`, and each task's interpretation list as `t<task>/readings.json`. The × PRO settings use the programs of their base settings; in the preference settings, the second user's programs are copies of the first user's (same prompt).

**`results.jsonl`**: one line per (method, task, stream order), with `failures`, `expert_calls` (queries), `llm_program_calls` (repairs or synthesized programs), `n_stream` (deployment scenes), `held_error` (error of the final program on the held-out 30% of test scenes) and `final` (the final program). Methods: `naive` = Naive DAgger, `ensemble` = EnsembleDAgger, `ask_first` = AskFirst, `ens_interp` = InterpEnsembleDAgger. The `exp` field keeps the setting's internal name from the original runs.

</details>

<details>
<summary><b>Rerunning the experiments</b></summary>

<br>

LLM calls go through command-line agents: models named `gpt-*` through the [codex CLI](https://github.com/openai/codex), and models named `claude-*` through Claude Code (`claude -p`, all tools disabled). In the paper, GPT-6.1 (`gpt-6.1-sol`) wrote the programs and GPT-6.2 (`gpt-6.2-sol`) the repairs and synthesized programs. In the Claude runs, Claude Opus 5.5 (`claude-opus-5-5`) wrote all of them.

```sh
scripts/run_dagger.sh gpt       # deployment comparison on the released programs -> results_rerun/
scripts/run_dagger.sh claude
scripts/generate_programs.sh data/gpt/libero_90 12,13,14,15,16,17,60,63,64,65,66,67,68   # new programs
```

Repairs and synthesized programs are new LLM samples, so a rerun gives close but not identical numbers.

Recording scenes, rollouts and Fig. 1 need the simulators under `third_party/` (ignored by git):

- `third_party/LIBERO`: [LIBERO](https://github.com/Lifelong-Robot-Learning/LIBERO), for LIBERO-Spatial, LIBERO-10, LIBERO-90 and LIBERO-Object.
- `third_party/LIBERO-PRO`: the LIBERO-PRO fork with its perturbed suites (run with `ICD_LIBERO=pro`). `third_party/LIBERO-PRO-hf`: the `libero_10_swap` initial states from the Hugging Face dataset `zhouxueyang/LIBERO-Pro`.
- `third_party/cap_tabletop`: the PyBullet tabletop simulator released with [Code as Policies](https://code-as-policies.github.io), with its own virtual environment.
- `third_party/capx`: a [CaP-X](https://proceedings.mlr.press/v306/fu26u.html) checkout, for the pilot only.

Fig. 1: `python paper/figures/src/make_fig1.py` (LIBERO, plus `pip install imageio pillow`). Fig. 2: `paper/figures/src/render_fig2.sh` (headless Chrome).

</details>

<details>
<summary><b>Compute</b></summary>

<br>

Replay and statistics run on a laptop CPU; running all members of a pool on one scene takes under 2 ms. The released GPT runs used 652 program-generation calls and 1,992 repair or synthesis calls during deployment; the Claude runs used 682 and 1,507. Per-call token counts for part of the Claude runs are in `results/claude/usage.jsonl`.

</details>

## License

MIT (see [LICENSE](LICENSE)). Scenes are derived from LIBERO, LIBERO-PRO and the Code as Policies simulator under their own licenses.
