"""Record LIBERO-10 pick-and-place scenes (original + LIBERO-PRO swap) as scenes.jsonl rows.

  original init states 0..24 -> split "val"   (family "original")
  original init states 25..49 -> split "test" (family "original")
  LIBERO-PRO libero_10_swap init states 0..49 -> split "test" (family "pro_swap")

Correct actions come from each BDDL goal (multi-step), table regions from the sim.
LIBERO-PRO init files are read with safe_init (numpy-only unpickler).

  python record_long.py --tasks 0,1,4,6,7 --out ../data/gpt/libero_10/scenes.jsonl
"""
import argparse
import json
import os

import numpy as np

import perturb
import safe_init
import sim
from primitives import Robot
from scenes import SETTLE_STEPS, goal_actions, scene_row, table_regions

PRO = os.path.join(sim.ROOT, "third_party", "LIBERO-PRO-hf")


def rows_for(suite, task_id, bddl_path, inits, idxs, family, split, source, offset=0, prefix="L"):
    env, task, _ = sim.make_env(suite, task_id, bddl_file=bddl_path)
    text = open(bddl_path).read()
    out = []
    for i in idxs:
        env.reset()
        env.set_init_state(inits[i])
        for _ in range(SETTLE_STEPS):
            env.step(np.zeros(7))
        r = Robot(env)
        regions = table_regions(r, text)
        correct = goal_actions(text, set(r.object_names()), r.fixture_names(), regions)
        row = scene_row(r, scene_id=f"{prefix}{task_id}_{family}_{i + offset:03d}", suite=suite, task=task_id,
                        family=family, split=split, seed=i + offset, instruction=task.language,
                        correct=correct, source=f"{source}:{i}")
        row["regions"] = regions
        out.append(row)
    env.close()
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--tasks", default="0,1,4,6,7")
    p.add_argument("--suite", default="libero_10",
                   help="libero_10 (+ LIBERO-PRO swap scenes) or another suite (original scenes only)")
    p.add_argument("--out", required=True)
    a = p.parse_args()
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w") as f:
        for t in (int(x) for x in a.tasks.split(",")):
            env, task, inits = sim.make_env(a.suite, t)
            env.close()
            orig = perturb.original_bddl(task)
            pre = "L" if a.suite == "libero_10" else "N"
            rows = rows_for(a.suite, t, orig, inits, range(0, 25), "original", "val", "libero_init", prefix=pre)
            rows += rows_for(a.suite, t, orig, inits, range(25, 50), "original", "test", "libero_init", prefix=pre)
            if a.suite != "libero_10":
                for r in rows:
                    f.write(json.dumps(r) + "\n")
                print(f"task {t}: {len(rows)} scenes; correct={rows[0]['correct']}", flush=True)
                continue
            pro_bddl = os.path.join(PRO, "bddl_files", "libero_10_swap", task.bddl_file)
            pro_init = os.path.join(PRO, "init_files", "libero_10_swap", task.bddl_file.replace(".bddl", ".pruned_init"))
            pinits = safe_init.load_init_states(pro_init)
            rows += rows_for("libero_10", t, pro_bddl, pinits, range(len(pinits)), "pro_swap", "test",
                             "libero_pro_swap")
            for r in rows:
                f.write(json.dumps(r) + "\n")
            print(f"task {t}: {len(rows)} scenes; correct={rows[0]['correct']}; "
                  f"regions={[x['name'] for x in rows[0]['regions']][:3]}...", flush=True)
