"""Preference tasks on LIBERO-Object scenes, from the repository root:

    python -m taskgen.libero_object --orig scenes_orig.jsonl --out data/gpt/libero_object/scenes.jsonl

Each instruction names a category of groceries ("put the dairy products in the basket"). Which
items belong to it is the user's preference, as in TidyBot (Wu et al., 2023): most instructions
come with two users who agree on the core items and disagree on borderline ones (is chocolate
pudding a dairy product?). Both users get the same instruction, the same validation scenes and
the same test scenes; only the correct answer differs. "put the canned food in the basket" has
one user and no borderline item, as a control.

Scenes are the 500 recorded LIBERO-Object initial states (10 object sets of 6 groceries, 50
initial states each). A scene is used when it holds at least one core item. Validation scenes
(initial states 0..24) come only from object sets without a borderline item, so borderline items
first appear at deployment, like TidyBot's unseen objects; test scenes (initial states 25..49)
come from every usable object set, N_VAL and N_TEST per task (sampled).
"""
import argparse
import json
import os
from collections import Counter

import numpy as np

N_VAL, N_TEST = 25, 105

# (instruction, {user: items}); items are LIBERO object names without the _1 suffix
INSTRUCTIONS = [
    ("put the sauces in the basket",
     [{"bbq_sauce", "tomato_sauce", "ketchup"},
      {"bbq_sauce", "tomato_sauce", "ketchup", "salad_dressing"}]),
    ("put the dairy products in the basket",
     [{"milk", "butter", "cream_cheese"},
      {"milk", "butter", "cream_cheese", "chocolate_pudding"}]),
    ("put the things that go in the fridge in the basket",
     [{"milk", "butter", "cream_cheese", "orange_juice"},
      {"milk", "butter", "cream_cheese", "orange_juice", "ketchup", "salad_dressing"}]),
    ("put the breakfast items in the basket",
     [{"milk", "orange_juice"},
      {"milk", "orange_juice", "butter", "cream_cheese"}]),
    ("put the tomato products in the basket",
     [{"tomato_sauce", "ketchup"},
      {"tomato_sauce", "ketchup", "bbq_sauce", "alphabet_soup"}]),
    ("put the canned food in the basket",
     [{"alphabet_soup", "tomato_sauce"}]),
]
# task id -> (instruction index, user index); the two users of an instruction get ids 2i, 2i+1
TASKS = {}
for _i, (_, _users) in enumerate(INSTRUCTIONS):
    for _u in range(len(_users)):
        TASKS[2 * _i + _u] = (_i, _u)


def kind(obj_id):
    return obj_id.rsplit("_", 1)[0]


def task_scenes(rows, task, rng):
    i, u = TASKS[task]
    instruction, users = INSTRUCTIONS[i]
    core, wanted = set.intersection(*users), users[u]
    border = set.union(*users) - core
    out = []
    for split, n in (("val", N_VAL), ("test", N_TEST)):
        pool = []
        for r in rows:
            kinds = {kind(o["id"]) for o in r["objects"]}
            if r["split"] != split or not kinds & core or (split == "val" and kinds & border):
                continue
            pool.append(r)
        pool = [pool[j] for j in sorted(rng.choice(len(pool), min(n, len(pool)), replace=False))]
        for k, r in enumerate(pool):
            basket = next(o["id"] for o in r["objects"] if o["category"] == "basket")
            correct = [a for o in sorted(r["objects"], key=lambda o: o["id"]) if kind(o["id"]) in wanted
                       for a in (["grasp", o["id"]], ["place_on", basket])]
            out.append(dict(r, task=task, instruction=instruction, correct=correct, split=split,
                            family="original" if split == "val" else
                            ("borderline" if {kind(o["id"]) for o in r["objects"]} & border else "core_only"),
                            scene_id=f"O{task}_{split}_{k:03d}", source=r["scene_id"],
                            seed=task * 100_000 + (0 if split == "val" else 50_000) + k))
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--orig", required=True, help="record_long.py --suite libero_object output")
    p.add_argument("--out", required=True)
    p.add_argument("--seed", type=int, default=0)
    a = p.parse_args(argv)
    rows = [json.loads(l) for l in open(a.orig)]
    out = []
    for t in sorted(TASKS):
        s = task_scenes(rows, t, np.random.default_rng([a.seed, t // 2]))   # both users: same scenes
        out += s
        i, u = TASKS[t]
        print(f"task {t} \"{INSTRUCTIONS[i][0]}\" user {u}: {sorted(INSTRUCTIONS[i][1][u])}; "
              f"{dict(Counter((x['split'], x['family']) for x in s))}")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w") as f:
        for s in out:
            f.write(json.dumps(s) + "\n")
    print(f"wrote {len(out)} scenes")


if __name__ == "__main__":
    main()
