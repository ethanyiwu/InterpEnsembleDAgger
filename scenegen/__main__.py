"""Generate test scenes for every task and family and write ``scenes.jsonl``.

Usage (from the repository root):

    # real run: templates = the original (val) scenes recorded from LIBERO
    python -m scenegen --val scenes_val.jsonl --out data/gpt/libero_spatial/scenes.jsonl

    # before the val scenes exist: one built-in task-0 layout as the template
    python -m scenegen --builtin --out dev/scenes.jsonl

The output contains the val scenes (copied unchanged) followed by the test scenes.
"""
import argparse
import json
import os
import sys
from collections import Counter

from . import checker, families

# Real object numbers from LIBERO-Spatial task 0. The fixture
# and gripper values are placeholders; use --val for real runs.
BUILTIN_TEMPLATE = {
    "scene_id": "builtin_t0", "suite": "libero_spatial", "family": "original", "split": "val",
    "objects": [
        {"id": "akita_black_bowl_1", "category": "bowl", "description": "black bowl",
         "pos": [-0.063, 0.202, 0.925], "size": [0.107, 0.107, 0.051]},
        {"id": "akita_black_bowl_2", "category": "bowl", "description": "black bowl",
         "pos": [-0.188, 0.320, 0.925], "size": [0.107, 0.107, 0.051]},
        {"id": "glazed_rim_porcelain_ramekin_1", "category": "ramekin", "description": "ramekin",
         "pos": [-0.198, 0.189, 0.921], "size": [0.089, 0.089, 0.042]},
        {"id": "plate_1", "category": "plate", "description": "plate",
         "pos": [0.053, 0.206, 0.909], "size": [0.137, 0.138, 0.019]},
        {"id": "cookies_1", "category": "cookie_box", "description": "cookie box",
         "pos": [0.058, 0.026, 0.909], "size": [0.083, 0.062, 0.019]}],
    "fixtures": [{"id": "flat_stove_1", "category": "stove", "description": "stove",
                  "pos": [-0.26, -0.13, 0.91], "size": [0.20, 0.20, 0.03]}],
    "gripper": [-0.20, 0.00, 1.17],
}


def read_jsonl(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--val", help="scenes.jsonl with the original (val) scenes to use as templates")
    src.add_argument("--builtin", action="store_true", help="use the built-in task-0 layout (dev only)")
    p.add_argument("--out", required=True)
    p.add_argument("--tasks", default="0,1,2,6,8")
    p.add_argument("--families", default=",".join(families.FAMILIES))
    p.add_argument("--n", type=int, default=30, help="scenes per task and family")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--pad", type=float, default=0.06, help="workspace padding around template positions (m)")
    p.add_argument("--near-tie-max", type=float, default=families.NEAR_TIE_MAX,
                   help="near_tie keeps scenes whose checker margin is at most this (m)")
    p.add_argument("--box", default=None,
                   help="x0,y0,x1,y1 world xy box for object positions; overrides the template-derived box")
    p.add_argument("--table-center", default=None,
                   help="x,y of the table centre for task 2; default: fitted from val scenes, else (0,0)")
    a = p.parse_args(argv)

    tasks = [int(t) for t in a.tasks.split(",")]
    families.NEAR_TIE_MAX = a.near_tie_max
    fams = a.families.split(",")
    if a.val:
        val = [s for s in read_jsonl(a.val) if s.get("split") == "val"]
    else:
        print("WARNING: --builtin uses one task-0 layout with placeholder fixtures/gripper. Dev only.",
              file=sys.stderr)
        val = [dict(BUILTIN_TEMPLATE, task=t, scene_id=f"builtin_t{t}") for t in tasks]

    if a.table_center:
        tc = tuple(float(v) for v in a.table_center.split(","))
    else:
        tc = checker.fit_table_center(val) if a.val else None
    tc = tc or checker.TABLE_CENTER
    print(f"table centre for task 2: {tc}")

    if a.val:   # sanity check: the checker must reproduce LIBERO's own labels
        for t, (ok, n, bad) in sorted(checker.agreement_on_val(val, tc).items()):
            flag = "" if ok == n else f"   <-- check phrase definition, e.g. {bad[:3]}"
            print(f"checker vs LIBERO on original scenes, task {t}: {ok}/{n}{flag}")

    out = [] if a.builtin else list(val)
    for t in tasks:
        tmpl = [s for s in val if s["task"] == t]
        if not tmpl:
            sys.exit(f"no val scenes for task {t}")
        if a.box:
            v = [float(x) for x in a.box.split(",")]
            box = (families.np.array(v[:2]), families.np.array(v[2:]))
        else:
            box = families.workspace(tmpl, a.pad)
        print(f"task {t}: object box x[{box[0][0]:.3f},{box[1][0]:.3f}] y[{box[0][1]:.3f},{box[1][1]:.3f}]")
        for fam in fams:
            out += families.generate(tmpl, t, fam, a.n, box, tc, a.seed)

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w") as f:
        for s in out:
            f.write(json.dumps(s) + "\n")
    c = Counter((s["task"], s["family"]) for s in out)
    print(f"wrote {len(out)} scenes to {a.out}")
    for (t, fam), n in sorted(c.items()):
        print(f"  task {t:2d} {fam:11s} {n}")


if __name__ == "__main__":
    main()
