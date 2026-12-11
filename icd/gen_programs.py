"""Ask codex for every program of an experiment: P, P_assert and candidates.

Prompts are built from the val scenes (no simulator needed). Writes
<exp>/programs/t<task>/<name>.py, the prompt next to it (<name>_prompt.md), and one
row per program in <exp>/programs/manifest.jsonl.

  python gen_programs.py --exp ../data/gpt/libero_spatial --tasks 0,1,2,6,8

Per task: P (example = val scene 0); P_assert (P's prompt + "assert your assumptions");
5 independent candidates (same prompt, example = val scenes 1..5); 5 rewrites (P's
prompt + P's code + "write a different program").
"""
import argparse
import json
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor

from generate import PROMPT, call_llm, extract_code
from replay import ReplayRobot

API_DOC = """\
- `robot.objects()` -> list of `Obj` (in arbitrary order). Each `Obj` has:
  - `.category`: str, e.g. "bowl", "plate", "mug", "basket", "can"
  - `.description`: str, e.g. "black bowl", "white mug", "alphabet soup can"
  - `.pos`: (x, y, z) center position in meters (x forward, y left, z up)
  - `.size`: (dx, dy, dz) bounding-box size in meters
- `robot.fixtures()` -> list of `Obj` for furniture ("cabinet", "stove").
- `robot.gripper_pos()` -> (x, y, z) of the gripper.
- `robot.grasp(obj)`: pick up `obj`. Raises `PrimitiveError` if the grasp fails.
- `robot.place_on(obj)`: put the held object on top of `obj` (or into it, for a basket).
- `robot.place_at(x, y)`: put the held object down on the table at position (x, y).
The `math` module is available. Use plain Python; do not import other modules.
"""

ASSERT_NOTE = """
## Extra requirement
Add `assert` statements that check every assumption your program relies on about the scene
(for example, how many objects of each kind there are, or how they are arranged), so that the
program stops instead of acting when one of those assumptions does not hold.
"""

REWRITE_NOTE = """
## Existing program
Here is a program that already solves this task on the example scene:
```python
{code}
```
Write a *different* program for the same task. It must still complete the task correctly, but
identify the objects in a different way where that is reasonable.
"""


def describe(scene):
    r = ReplayRobot(scene)
    objs = "\n".join(f"  {o.description:24s} category={o.category:13s} pos={o.pos} size={o.size}"
                     for o in r.objects())
    fix = ", ".join(o.category for o in r.fixtures())
    return objs, fix, r.gripper_pos()


def base_prompt(scene):
    objs, fix, grip = describe(scene)
    return PROMPT.format(language=scene["instruction"], api=API_DOC, objects=objs, fixtures=fix, gripper=grip)


def cli_version(model):
    """Version of the CLI that runs the model, recorded in the manifest."""
    cli = "claude" if model.startswith("claude") else "codex"
    return subprocess.run([cli, "--version"], capture_output=True, text=True).stdout.strip()


def ask(job, exp, model):
    path = os.path.join(exp, job["program"])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path.replace(".py", "_prompt.md"), "w").write(job["prompt_text"])
    t0 = time.time()
    for attempt in range(3):
        try:
            code = extract_code(call_llm(job["prompt_text"], model, timeout=600))
            break
        except Exception as e:  # noqa: BLE001  (codex hiccup: retry)
            err = e
    else:
        raise RuntimeError(f"{job['program']}: {err}")
    open(path, "w").write(code)
    row = {k: job[k] for k in ("program", "task", "role", "prompt", "example_scene")}
    row.update(model=model, cli=cli_version(model), seconds=round(time.time() - t0, 1))
    print(json.dumps(row), flush=True)
    return row


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--exp", required=True)
    p.add_argument("--tasks", default="0,1,2,6,8")
    p.add_argument("--n_independent", type=int, default=5)
    p.add_argument("--n_rewrite", type=int, default=5)
    p.add_argument("--model", default="gpt-6.1-sol")
    p.add_argument("--workers", type=int, default=4)
    a = p.parse_args()
    scenes = [json.loads(l) for l in open(os.path.join(a.exp, "scenes.jsonl")) if l.strip()]
    manifest = os.path.join(a.exp, "programs", "manifest.jsonl")
    os.makedirs(os.path.dirname(manifest), exist_ok=True)
    done = {json.loads(l)["program"] for l in open(manifest)} if os.path.exists(manifest) else set()

    def save(row):
        with open(manifest, "a") as f:
            f.write(json.dumps(row) + "\n")

    tasks = [int(t) for t in a.tasks.split(",")]
    val = {t: [s for s in scenes if s["task"] == t and s["split"] == "val"] for t in tasks}

    # stage 1: P, P_assert, independent candidates (all in parallel)
    jobs = []
    for t in tasks:
        v = val[t]
        bp = base_prompt(v[0])
        jobs.append(dict(program=f"programs/t{t}/P.py", task=t, role="P", prompt="P",
                         example_scene=v[0]["scene_id"], prompt_text=bp))
        jobs.append(dict(program=f"programs/t{t}/P_assert.py", task=t, role="P_assert", prompt="P_assert",
                         example_scene=v[0]["scene_id"], prompt_text=bp + ASSERT_NOTE))
        for k in range(a.n_independent):
            s = v[(k + 1) % len(v)]
            jobs.append(dict(program=f"programs/t{t}/cand_{k:02d}.py", task=t, role="candidate",
                             prompt="independent", example_scene=s["scene_id"], prompt_text=base_prompt(s)))
    jobs = [j for j in jobs if j["program"] not in done]
    with ThreadPoolExecutor(a.workers) as ex:
        for row in ex.map(lambda j: ask(j, a.exp, a.model), jobs):
            save(row)

    # stage 2: rewrites of P
    jobs = []
    for t in tasks:
        code = open(os.path.join(a.exp, "programs", f"t{t}", "P.py")).read()
        bp = base_prompt(val[t][0])
        for k in range(a.n_rewrite):
            i = a.n_independent + k
            jobs.append(dict(program=f"programs/t{t}/cand_{i:02d}.py", task=t, role="candidate",
                             prompt="rewrite", example_scene=val[t][0]["scene_id"],
                             prompt_text=bp + REWRITE_NOTE.format(code=code.strip())))
    jobs = [j for j in jobs if j["program"] not in done]
    with ThreadPoolExecutor(a.workers) as ex:
        for row in ex.map(lambda j: ask(j, a.exp, a.model), jobs):
            save(row)


if __name__ == "__main__":
    main()
