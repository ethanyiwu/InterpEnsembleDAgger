"""Record LIBERO's original scenes as ``split: "val"`` rows of scenes.jsonl.

One row per (task, initial state). Positions are read after objects settle, and
``correct`` comes from the task's BDDL goal.

  python record_val.py --tasks 0,1,2,6,8 --out ../scenes_val.jsonl
"""
import argparse
import json
import os

import numpy as np

import perturb
import sim
from primitives import Robot
from scenes import SETTLE_STEPS, bddl_goal_actions, scene_row


def record(suite, task_id, n_inits=None):
    env, task, inits = sim.make_env(suite, task_id)
    correct = bddl_goal_actions(open(perturb.original_bddl(task)).read())
    rows = []
    for i in range(len(inits) if n_inits is None else min(n_inits, len(inits))):
        env.reset()
        env.set_init_state(inits[i])
        for _ in range(SETTLE_STEPS):
            env.step(np.zeros(7))
        rows.append(scene_row(Robot(env), scene_id=f"t{task_id}_original_{i:03d}", suite=suite,
                              task=task_id, family="original", split="val", seed=i,
                              instruction=task.language, correct=correct, source=f"libero_init:{i}"))
    env.close()
    return rows


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--suite", default="libero_spatial")
    p.add_argument("--tasks", default="0,1,2,6,8")
    p.add_argument("--n", type=int, default=None, help="initial states per task (default: all 50)")
    p.add_argument("--out", required=True)
    a = p.parse_args()
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w") as f:
        for t in (int(x) for x in a.tasks.split(",")):
            rows = record(a.suite, t, a.n)
            for r in rows:
                f.write(json.dumps(r) + "\n")
            print(f"task {t}: {len(rows)} scenes, correct = {rows[0]['correct']}", flush=True)
