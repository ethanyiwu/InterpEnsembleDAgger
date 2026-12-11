"""Table II of the paper: do sampled programs agree with the deployed program P?
(run from the repository root):

  python paper/figures/src/collapse.py

For every instruction (first user only in the preference settings), the ten non-interpretation
programs (cand_00..04 sampled from other example scenes, cand_05..09 rewrites of P) are replayed on
every test scene. A program is "identical" if its actions and exit status equal P's on every test
scene; "P wrong" means P fails at least one test scene.
"""
import glob
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "icd"))
import replay  # noqa: E402

SETTINGS = [  # title, data folder, tasks (first user of each instruction)
    ("LIBERO-Spatial", "libero_spatial", [0, 1, 2, 6, 8]),
    ("LIBERO-10", "libero_10", [0, 1, 4, 6, 7]),
    ("LIBERO-90", "libero_90", [12, 13, 14, 15, 16, 17, 60, 63, 64, 65, 66, 67, 68]),
    ("LIBERO-Object", "libero_object", [0, 2, 4, 6, 8, 10]),
    ("CaP tabletop", "cap_tabletop", [0, 2, 4, 6, 8, 10, 12]),
]


def task_stats(exp, task, scenes):
    test = [s for s in scenes if s["task"] == task and s["split"] == "test"]
    d = os.path.join(exp, "programs", f"t{task}")

    def decisions(path):
        f = replay.load_program(path)
        return [replay.replay_one(f, s) for s in test]

    p = decisions(os.path.join(d, "P.py"))
    p_key = [(tuple(map(tuple, r[0])), r[1]) for r in p]
    others = sorted(glob.glob(os.path.join(d, "cand_*.py")))
    same = 0
    for path in others:
        o = decisions(path)
        same += [(tuple(map(tuple, r[0])), r[1]) for r in o] == p_key
    return not all(r[3] for r in p), same, len(others)


def main():
    out = {}
    for llm, name in (("gpt", "GPT-6.1"), ("claude", "Claude Opus 5.5")):
        print(f"== {name}")
        for title, setting, tasks in SETTINGS:
            exp = os.path.join(ROOT, "data", llm, setting)
            scenes = [json.loads(l) for l in open(os.path.join(exp, "scenes.jsonl"))]
            st = [task_stats(exp, t, scenes) for t in tasks]
            wrong = sum(w for w, _, _ in st)
            all_same = sum(w and s == n for w, s, n in st)
            share = sum(s / n for _, s, n in st) / len(st)
            out.setdefault(llm, {})[title] = {"tasks": len(st), "p_wrong": wrong, "all_identical": all_same,
                                              "mean_share_identical": share}
            print(f"{title:16s} ({len(st):2d}) P wrong {wrong:2d}  all 10 identical {all_same:2d}  "
                  f"mean share identical {share:.2f}")
    json.dump(out, open(os.path.join(os.path.dirname(__file__), "collapse.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
