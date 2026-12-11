"""Test scenes for LIBERO-90 tasks whose instruction picks objects by rank (front/back/middle,
left/right), from the repository root:

    python -m taskgen.libero90 --val scenes_orig.jsonl --out data/gpt/libero_90/scenes.jsonl

Rules, checked against LIBERO's own goal on all 50 original scenes of every task:
  front = largest x (towards the camera), back = smallest x, middle = the one in between;
  left = smallest y (the camera's left, as in LIBERO-10's "left plate"), right = largest y.
A rank must win by MARGIN, else the scene has no clear answer and is discarded.

Families (as scenegen's for LIBERO-Spatial): the original scenes (val 0..24, test 25..49),
relocation (every object at a new random non-overlapping position inside the tasks' workspace,
at most 0.80 m from the robot base) and near_tie (relocation scenes where the deciding rank wins
by less than NEAR_TIE_MAX).
"""
import argparse
import json
import os
from collections import Counter

import numpy as np

from scenegen.families import CLEARANCE, workspace

MARGIN, NEAR_TIE_MAX = 0.03, 0.06
BASE, REACH = np.array([-0.66, 0.0]), 0.80
AXIS = {"front": (0, -1), "back": (0, 1), "middle": (0, 0), "left": (1, 1), "right": (1, -1)}

# task -> list of steps; a step is (what to grasp, where to put it).
# ("rank", category, word) picks by rank; ("cat", category) is the only object of that category.
BOWL = "bowl"
TASKS = {
    12: [(("rank", BOWL, "back"), ("cat", "plate"))],
    13: [(("rank", BOWL, "front"), ("cat", "plate"))],
    14: [(("rank", BOWL, "middle"), ("cat", "plate"))],
    15: [(("rank", BOWL, "middle"), ("fixture", "cabinet"))],
    16: [(("rank", BOWL, "front"), ("rank", BOWL, "middle"))],
    17: [(("rank", BOWL, "middle"), ("rank", BOWL, "back"))],
    60: [(("rank", BOWL, "left"), ("cat", "tray"))],
    63: [(("rank", BOWL, "left"), ("rank", BOWL, "right")), (("rank", BOWL, "right"), ("cat", "tray"))],
    64: [(("rank", BOWL, "right"), ("rank", BOWL, "left")), (("rank", BOWL, "left"), ("cat", "tray"))],
    65: [(("desc", "red mug"), ("rank", "plate", "left"))],
    66: [(("desc", "red mug"), ("rank", "plate", "right"))],
    67: [(("desc", "white mug"), ("rank", "plate", "left"))],
    68: [(("desc", "yellow and white mug"), ("rank", "plate", "right"))],
}


def rank(objs, word):
    """(chosen object, winning margin) for a rank word among ``objs``."""
    ax, sign = AXIS[word]
    v = sorted((o["pos"][ax], i) for i, o in enumerate(objs))
    if word == "middle":
        if len(v) != 3:
            return None, 0.0
        return objs[v[1][1]], min(v[1][0] - v[0][0], v[2][0] - v[1][0])
    best, second = (v[0], v[1]) if sign > 0 else (v[-1], v[-2])
    return objs[best[1]], abs(second[0] - best[0])


def resolve(scene, ref):
    if ref[0] == "rank":
        return rank([o for o in scene["objects"] if o["category"] == ref[1]], ref[2])
    if ref[0] == "fixture":
        fx = [o for o in scene["fixtures"] if o["category"] == ref[1]]
        return (fx[0], np.inf) if len(fx) == 1 else (None, 0.0)
    key = "category" if ref[0] == "cat" else "description"
    objs = [o for o in scene["objects"] if o[key] == ref[1]]
    return (objs[0], np.inf) if len(objs) == 1 else (None, 0.0)


def correct_actions(scene, task):
    """(actions, smallest margin of any rank used), or (None, margin) if some rank is unclear."""
    acts, margin = [], np.inf
    for what, where in TASKS[task]:
        for ref, act in ((what, "grasp"), (where, "place_on")):
            o, m = resolve(scene, ref)
            margin = min(margin, m)
            if o is None or m < MARGIN:
                return None, margin
            acts.append([act, o["id"]])
    return acts, margin


def relayout(template, box, rng, tries=200):
    objs = [dict(o) for o in template["objects"]]
    placed = list(template["fixtures"])
    for i in rng.permutation(len(objs)):
        half = np.asarray(objs[i]["size"][:2]) / 2
        for _ in range(tries):
            p = rng.uniform(box[0] + half, box[1] - half)
            if np.linalg.norm(p - BASE) > REACH:
                continue
            lo, hi = p - half, p + half
            if all(np.any(lo - CLEARANCE >= np.asarray(q["pos"][:2]) + np.asarray(q["size"][:2]) / 2) or
                   np.any(hi + CLEARANCE <= np.asarray(q["pos"][:2]) - np.asarray(q["size"][:2]) / 2)
                   for q in placed):
                break
        else:
            return None
        objs[i] = dict(objs[i], pos=[round(float(p[0]), 3), round(float(p[1]), 3), objs[i]["pos"][2]])
        placed.append(objs[i])
    return objs


def generate(templates, task, family, n, box, seed):
    rng = np.random.default_rng([seed, task, {"relocation": 1, "near_tie": 3}[family]])
    out = []
    for _ in range(n * 500):
        if len(out) == n:
            break
        t = templates[int(rng.integers(len(templates)))]
        objs = relayout(t, box, rng)
        if objs is None:
            continue
        s = dict(t, objects=objs)
        acts, m = correct_actions(s, task)
        if acts is None or (family == "near_tie" and m > NEAR_TIE_MAX):
            continue
        k = len(out)
        out.append(dict(s, scene_id=f"N{task}_{family}_{k:03d}", family=family, split="test",
                        seed=task * 100_000 + {"relocation": 1, "near_tie": 3}[family] * 10_000 + k,
                        correct=acts, source=f"relayout:{t['scene_id']}", regions=[]))
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--val", required=True, help="original scenes from record_long.py --suite libero_90")
    p.add_argument("--out", required=True)
    p.add_argument("--n", type=int, default=40, help="scenes per task and generated family")
    p.add_argument("--seed", type=int, default=0)
    a = p.parse_args(argv)
    rows = [json.loads(l) for l in open(a.val)]
    out = []
    for t in sorted(TASKS):
        orig = [r for r in rows if r["task"] == t]
        agree = sum(correct_actions(r, t)[0] == r["correct"] for r in orig)
        print(f"task {t} \"{orig[0]['instruction']}\": rule agrees with LIBERO on {agree}/{len(orig)} originals")
        box = workspace(orig, 0.06)
        out += orig
        for fam in ("relocation", "near_tie"):
            out += generate([r for r in orig if r["split"] == "val"], t, fam, a.n, box, a.seed)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w") as f:
        for s in out:
            f.write(json.dumps(s) + "\n")
    print(f"wrote {len(out)} scenes: {dict(Counter((s['family']) for s in out))}")


if __name__ == "__main__":
    main()
