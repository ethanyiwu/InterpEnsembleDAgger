"""Tasks on Code as Policies tabletop scenes (captable/record.py), from the repository root:

    python -m taskgen.captable --orig scenes_orig.jsonl --out data/gpt/cap_tabletop/scenes.jsonl

The instructions use the colour words of the CaP demo ("sun-colored", "ocean-colored", ...) and
its own example of an ambiguous instruction, "the closest bowl" (closest to the block, or to the
robot?). As in taskgen.libero_object, every instruction but the control comes with two users who
read it differently; both get the same scenes and only the correct answer differs. Validation
scenes are ones where the two users agree, so the disagreement first shows at deployment; test
scenes are any scene where the instruction applies. "put the red block in the green bowl" has
one user and no ambiguity, as a control.
"""
import argparse
import json
import os
from collections import Counter

import numpy as np

N_VAL, N_TEST = 25, 105
MARGIN = 0.03                       # "closest" must win by this much under every reading
BASE = np.zeros(2)                  # robot base in our frame


def colour_task(target, users):
    return {"kind": "colour", "target": target, "users": users}


INSTRUCTIONS = [
    ("put the warm-colored blocks in the gray bowl",
     colour_task("gray", [{"red", "orange", "yellow"}, {"red", "orange", "yellow", "pink", "brown"}])),
    ("put the cool-colored blocks in the brown bowl",
     colour_task("brown", [{"blue", "green", "cyan"}, {"blue", "green", "cyan", "purple"}])),
    ("put the sun-colored blocks in the blue bowl",
     colour_task("blue", [{"yellow"}, {"yellow", "orange"}])),
    ("put the ocean-colored blocks in the yellow bowl",
     colour_task("yellow", [{"blue"}, {"blue", "cyan"}])),
    ("put the forest-colored blocks in the pink bowl",
     colour_task("pink", [{"green"}, {"green", "brown"}])),
    ("put the red block on the closest bowl",
     {"kind": "closest", "block": "red", "users": ["block", "robot"]}),
    ("put the red block in the green bowl",
     colour_task("green", [{"red"}])),
]
TASKS = {}
for _i, (_, _spec) in enumerate(INSTRUCTIONS):
    for _u in range(len(_spec["users"])):
        TASKS[2 * _i + _u] = (_i, _u)


def colour(o):
    return o["description"].split(" ")[0]


def answer(scene, spec, user):
    """Correct actions for one user, or None if the instruction does not apply to the scene."""
    blocks = [o for o in scene["objects"] if o["category"] == "block"]
    bowls = [o for o in scene["objects"] if o["category"] == "bowl"]
    if spec["kind"] == "colour":
        target = [o for o in bowls if colour(o) == spec["target"]]
        core = set.intersection(*spec["users"])
        if not target or not any(colour(o) in core for o in blocks):
            return None
        return [a for o in sorted(blocks, key=lambda o: o["id"]) if colour(o) in spec["users"][user]
                for a in (["grasp", o["id"]], ["place_on", target[0]["id"]])]
    block = [o for o in blocks if colour(o) == spec["block"]]
    if not block or len(bowls) < 2:
        return None
    ref = np.asarray(block[0]["pos"][:2]) if spec["users"][user] == "block" else BASE
    d = sorted((np.linalg.norm(np.asarray(o["pos"][:2]) - ref), o["id"]) for o in bowls)
    if d[1][0] - d[0][0] < MARGIN:
        return None
    return [["grasp", block[0]["id"]], ["place_on", d[0][1]]]


def instruction_scenes(rows, i, rng):
    """{user: scenes} for instruction i; both users get the same scenes."""
    instruction, spec = INSTRUCTIONS[i]
    n_users = len(spec["users"])
    usable = []
    for r in rows:
        ans = [answer(r, spec, u) for u in range(n_users)]
        if all(a is not None for a in ans):
            usable.append((r, ans))
    out = {u: [] for u in range(n_users)}
    for split, n in (("val", N_VAL), ("test", N_TEST)):
        half = rows[: len(rows) // 2] if split == "val" else rows[len(rows) // 2:]
        ids = {r["scene_id"] for r in half}
        pool = [(r, ans) for r, ans in usable if r["scene_id"] in ids and
                (split == "test" or all(a == ans[0] for a in ans))]
        pick = sorted(rng.choice(len(pool), min(n, len(pool)), replace=False))
        for k, j in enumerate(pick):
            r, ans = pool[j]
            fam = "original" if split == "val" else ("disagree" if any(a != ans[0] for a in ans) else "agree")
            for u in range(n_users):
                t = 2 * i + u
                out[u].append(dict(r, task=t, instruction=instruction, correct=ans[u], split=split, family=fam,
                                   scene_id=f"C{t}_{split}_{k:03d}", source=r["scene_id"],
                                   seed=t * 100_000 + (0 if split == "val" else 50_000) + k))
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--orig", required=True, help="captable/record.py output")
    p.add_argument("--out", required=True)
    p.add_argument("--seed", type=int, default=0)
    a = p.parse_args(argv)
    rows = [json.loads(l) for l in open(a.orig)]
    out = []
    for i, (instruction, spec) in enumerate(INSTRUCTIONS):
        per_user = instruction_scenes(rows, i, np.random.default_rng([a.seed, i]))
        for u, s in per_user.items():
            out += s
            print(f"task {2 * i + u} \"{instruction}\" user {spec['users'][u]}: "
                  f"{dict(Counter((x['split'], x['family']) for x in s))}")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w") as f:
        for s in out:
            f.write(json.dumps(s) + "\n")
    print(f"wrote {len(out)} scenes")


if __name__ == "__main__":
    main()
