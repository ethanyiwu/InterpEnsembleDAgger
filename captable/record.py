"""Record scenes of the Code as Policies tabletop simulator (Liang et al., 2023) as scene rows.

The simulator (third_party/cap_tabletop, from the paper's Hugging Face demo) places blocks and
bowls of 10 colours at random on a 60 x 60 cm workspace in front of a UR5e and lets them settle
in PyBullet. Each recorded scene keeps every object's settled position and bounding box, in the
frame of our API (x forward from the robot base, y to the robot's left), which is the CaP frame
turned by 90 degrees: x_ours = -y_cap, y_ours = x_cap. Runs in the simulator's own venv:

  cd third_party/cap_tabletop && .venv/bin/python ../../captable/record.py \
      --n 600 --out ../../scenes_orig.jsonl

Scene k uses seed k: 4 blocks and 2 bowls with distinct colours (see sample_objects). Optionally
--execute replays the given scene's ``correct`` actions in the simulator and checks that every
grasped block ends up on its target (used to check that the tasks are physically doable).
"""
import argparse
import json
import os
import signal
import sys

import numpy as np

sys.path.insert(0, os.getcwd())                      # sim.py loads its URDFs relative to cwd
from consts import COLORS  # noqa: E402
from sim import PickPlaceEnv  # noqa: E402

COLOR_NAMES = list(COLORS)
RESET_TIMEOUT_S = 30
TARGET_BOWLS = ["gray", "brown", "blue", "yellow", "pink", "green"]   # taskgen.captable


def to_ours(p):
    return [round(float(-p[1]), 3), round(float(p[0]), 3), round(float(p[2]), 3)]


def sample_objects(rng, k):
    """4 blocks and 2 bowls; the first bowl cycles through the target bowls of taskgen.captable.
    sim.reset keeps objects 15 cm apart by rejection sampling with no limit, so 7 or more
    objects often hang it (main() also skips a seed whose reset takes over RESET_TIMEOUT_S)."""
    blocks = rng.choice(COLOR_NAMES, 4, replace=False)
    first = TARGET_BOWLS[k % len(TARGET_BOWLS)]
    second = rng.choice([c for c in COLOR_NAMES if c != first])
    return [f"{c} block" for c in blocks] + [f"{first} bowl", f"{second} bowl"]


def snapshot(env, k, names):
    objs = []
    for n in names:
        lo, hi = env._p.getAABB(env.obj_name_to_id[n])
        color, kind = n.split(" ")
        objs.append({"id": n.replace(" ", "_"), "category": kind, "description": n,
                     "pos": to_ours(env.get_obj_pos(n)),
                     "size": [round(hi[1] - lo[1], 3), round(hi[0] - lo[0], 3), round(hi[2] - lo[2], 3)]})
    return {"scene_id": f"C_{k:04d}", "suite": "cap_tabletop", "seed": k, "objects": objs, "fixtures": [],
            "gripper": to_ours(env.get_ee_pos()), "regions": []}


def execute(env, scene):
    """Run grasp/place_on pairs in the simulator; True if each grasped block lands on its target."""
    ok = True
    acts = scene["correct"]
    for (g, a), (p, b) in zip(acts[::2], acts[1::2]):
        src, dst = a.replace("_", " "), b.replace("_", " ")
        env.step({"pick": env.get_obj_pos(src)[:2], "place": env.get_obj_pos(dst)[:2]})
        ok &= bool(np.linalg.norm(np.array(env.get_obj_pos(src)[:2]) - env.get_obj_pos(dst)[:2]) < 0.05)
    return ok


def _timeout(*_):
    raise TimeoutError


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--n", type=int, default=600)
    p.add_argument("--start", type=int, default=0)
    p.add_argument("--out", default=None)
    p.add_argument("--execute", default=None, help="scenes.jsonl whose correct actions to run in the simulator")
    p.add_argument("--limit", type=int, default=50, help="with --execute: scenes to run")
    a = p.parse_args()
    env = PickPlaceEnv()
    if a.execute:
        scenes = [json.loads(l) for l in open(a.execute)][:a.limit]
        good = 0
        for s in scenes:
            k = int(s["source"].split("_")[1])        # recording seed (scene ids are C_<seed>)
            np.random.seed(k)
            env.reset(sample_objects(np.random.default_rng(k), k))
            good += execute(env, s)
        print(f"executed {len(scenes)} scenes: {good} with every block on its target")
        return
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w") as f:
        for k in range(a.start, a.start + a.n):
            names = sample_objects(np.random.default_rng(k), k)
            np.random.seed(k)                         # sim.reset places objects with np.random
            signal.signal(signal.SIGALRM, _timeout)
            signal.alarm(RESET_TIMEOUT_S)
            try:
                env.reset(names)
            except TimeoutError:
                print(f"seed {k}: reset timed out, skipped", flush=True)
                env = PickPlaceEnv()
                continue
            finally:
                signal.alarm(0)
            f.write(json.dumps(snapshot(env, k, names)) + "\n")
            f.flush()
    print(f"wrote {a.n} scenes to {a.out}")


if __name__ == "__main__":
    main()
