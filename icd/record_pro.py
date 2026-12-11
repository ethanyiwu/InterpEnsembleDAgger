"""Record LIBERO-PRO perturbations of our tasks as test rows of scenes.jsonl.

For each base task (e.g. libero_spatial 0) and each LIBERO-PRO suite that perturbs it
(<base>_swap, <base>_object, <base>_with_mug, ...), every initial state of the perturbed task
becomes one row: family "pro_<suffix>", split "test", instruction and ``correct`` from the
perturbed BDDL (multi-step goals as in record_long.py). Suites whose instruction differs from
the base task (lan, task) are skipped: they are new tasks, not new scenes of the same task.
Suites whose objects cannot be built (assets missing from LIBERO-PRO) are reported and skipped.

Needs third_party/LIBERO-PRO (see README.md) and runs with ICD_LIBERO=pro:

  ICD_LIBERO=pro python record_pro.py --base libero_10 \
      --tasks 0,1,4,6,7 --out ../libero_10_pro.jsonl
"""
import argparse
import json
import os
import re

import numpy as np

import safe_init
import sim
from primitives import Robot
from scenes import SETTLE_STEPS, goal_actions, scene_row, table_regions

if os.environ.get("ICD_LIBERO") != "pro":
    raise SystemExit("run with ICD_LIBERO=pro")

from libero.libero import benchmark, get_libero_path  # noqa: E402

PREFIX = {"libero_spatial": "t", "libero_10": "L"}     # scene_id prefixes used by the base sets


def task_key(bddl_file):
    """Task name without the scene prefix: LIVING_ROOM_SCENE2_put_x.bddl -> put_x."""
    stem = bddl_file[:-len(".bddl")]
    return stem.split("SCENE", 1)[1].split("_", 1)[1] if "SCENE" in stem else stem


def language(bddl_text):
    return re.search(r"\(:language\s+(.+?)\)\s*$", bddl_text, re.M).group(1).strip()


def record_suite(base, suite_name, task_id, bddl_path, init_path, suffix, instruction):
    inits = safe_init.load_init_states(init_path)
    text = open(bddl_path).read()
    env, _, _ = sim.make_env(base, task_id, bddl_file=bddl_path)
    rows = []
    for i in range(len(inits)):
        env.reset()
        env.set_init_state(inits[i])
        for _ in range(SETTLE_STEPS):
            env.step(np.zeros(7))
        r = Robot(env)
        regions = table_regions(r, text)
        correct = goal_actions(text, set(r.object_names()), r.fixture_names(), regions)
        row = scene_row(r, scene_id=f"{PREFIX.get(base, 'P')}{task_id}_pro_{suffix}_{i:03d}", suite=suite_name,
                        task=task_id, family=f"pro_{suffix}", split="test", seed=10_000 + i,
                        instruction=instruction, correct=correct, source=f"{suite_name}:{i}")
        row["regions"] = regions
        rows.append(row)
    env.close()
    return rows


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--base", required=True, help="libero_spatial or libero_10")
    p.add_argument("--tasks", required=True)
    p.add_argument("--suffixes", default=None, help="default: every perturbation suite with the same instruction")
    p.add_argument("--out", required=True)
    a = p.parse_args()
    bench = benchmark.get_benchmark_dict()
    base = bench[a.base]()
    want = {task_key(base.get_task(t).bddl_file): t for t in map(int, a.tasks.split(","))}
    # LIBERO's instruction (task.language) comes from the file name; the BDDL's own :language line
    # can differ even for the original task, so perturbed and original BDDLs are compared line to line.
    base_bddl_lang = {t: language(open(os.path.join(get_libero_path("bddl_files"), base.get_task(t).problem_folder,
                                                    base.get_task(t).bddl_file)).read()) for t in want.values()}
    suffixes = a.suffixes.split(",") if a.suffixes else sorted(
        k[len(a.base) + 1:] for k in bench if k.startswith(a.base + "_") and "temp" not in k)

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w") as f:
        for suf in suffixes:
            suite = bench[f"{a.base}_{suf}"]()
            for j in range(suite.n_tasks):
                task = suite.get_task(j)
                t = want.get(task_key(task.bddl_file))
                bddl = os.path.join(get_libero_path("bddl_files"), task.problem_folder, task.bddl_file)
                init = os.path.join(get_libero_path("init_states"), task.problem_folder, task.init_states_file)
                if t is None or not os.path.exists(bddl) or not os.path.exists(init):
                    continue
                if language(open(bddl).read()).lower() not in (base_bddl_lang[t].lower(),
                                                               base.get_task(t).language.lower()):
                    print(f"skip {a.base}_{suf} task {t}: instruction changed", flush=True)
                    continue
                try:
                    rows = record_suite(a.base, f"{a.base}_{suf}", t, bddl, init, suf, base.get_task(t).language)
                except Exception as e:  # noqa: BLE001  (missing asset, unknown goal target, ...)
                    print(f"FAIL {a.base}_{suf} task {t}: {type(e).__name__}: {str(e)[:160]}", flush=True)
                    continue
                for r in rows:
                    f.write(json.dumps(r) + "\n")
                extra = sorted({o["id"] for o in rows[0]["objects"]} - {x for x in sum(rows[0]["correct"], [])})
                print(f"{a.base}_{suf} task {t}: {len(rows)} scenes; correct={rows[0]['correct']}; "
                      f"other objects={extra}", flush=True)


if __name__ == "__main__":
    main()
