"""Copy each instruction's programs from its first user (even task) to its second user (odd task),
as done for LIBERO-Object and the CaP tabletop:

  python scripts/copy_second_user.py data/gpt/libero_object 1,3,5,7,9
  python scripts/copy_second_user.py data/gpt/cap_tabletop 1,3,5,7,9,11
"""
import json
import os
import shutil
import sys


def main(exp, tasks):
    man = os.path.join(exp, "programs", "manifest.jsonl")
    rows = [json.loads(l) for l in open(man)]
    new = []
    for t in tasks:
        src, dst = os.path.join(exp, "programs", f"t{t - 1}"), os.path.join(exp, "programs", f"t{t}")
        shutil.copytree(src, dst, dirs_exist_ok=True)
        for r in rows:
            if r["task"] == t - 1:
                prefix = r["example_scene"].split("_")[0]          # e.g. O4 -> O5
                new.append(dict(r, task=t, program=r["program"].replace(f"t{t - 1}/", f"t{t}/"),
                                example_scene=r["example_scene"].replace(prefix + "_", f"{prefix[0]}{t}_", 1),
                                copied_from=t - 1))
    with open(man, "a") as f:
        for r in new:
            f.write(json.dumps(r) + "\n")
    print(f"copied {len(new)} programs to the second users")


if __name__ == "__main__":
    main(sys.argv[1], [int(t) for t in sys.argv[2].split(",")])
