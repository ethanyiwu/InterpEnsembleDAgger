"""Interpretation ensembles: list the readings of an instruction, then one program per reading.

For each task:
  1. codex lists the distinct reasonable readings of the instruction (at most 6), given the
     API's coordinate convention and one example scene. The prompt only gives generic hints
     (reference frames, distance measures, meaning of spatial words), never a specific answer.
  2. codex writes one program per reading (the usual program prompt + "implement exactly
     this reading").
Programs are added to <exp>/programs/t<task>/interp_<k>.py and to manifest.jsonl with
role "candidate" and prompt "interpretation"; the readings go to programs/t<task>/readings.json.

  python gen_interpretations.py --exp ../data/gpt/libero_spatial --tasks 0,1,2,6,8
"""
import argparse
import json
import os
import re
import time
from concurrent.futures import ThreadPoolExecutor

from gen_programs import base_prompt, cli_version, describe
from generate import call_llm, extract_code

LIST_PROMPT = """A Python program will control a robot arm to carry out this instruction in a tabletop scene:
"{language}"

The program sees objects with a category, a description, a center position (x, y, z) in meters
(x forward, y left, z up) and a bounding-box size. Example scene:
{objects}
fixtures: {fixtures}

List the distinct, reasonable ways a program could interpret this instruction, i.e. different rules
for deciding which object(s) to pick up and where to put them. Consider, for example, different
reference frames, different ways of measuring distance or position, different meanings of the
spatial words, and different sets of objects that a category or descriptive word could cover.
Only list readings that would lead to different choices in some scene. At most 6.

Output only JSON: a list of objects {{"name": "<short name>", "reading": "<one precise sentence>"}}.
"""

IMPLEMENT_NOTE = """
## Interpretation to implement
Implement exactly this reading of the instruction, even if you would have chosen another one:
{name}: {reading}
"""


def readings_for(scene, model):
    objs, fix, _ = describe(scene)
    text = call_llm(LIST_PROMPT.format(language=scene["instruction"], objects=objs, fixtures=fix), model, timeout=600)
    m = re.search(r"\[.*\]", text, re.S)
    items = json.loads(m.group(0)) if m else []
    return [{"name": str(x.get("name", "")), "reading": str(x.get("reading", ""))} for x in items][:6], text


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--exp", required=True)
    p.add_argument("--tasks", required=True)
    p.add_argument("--model", default="gpt-6.1-sol")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--reuse-readings", action="store_true",
                   help="use programs/t<task>/readings.json when it exists instead of asking again")
    a = p.parse_args()
    scenes = [json.loads(l) for l in open(os.path.join(a.exp, "scenes.jsonl"))]
    manifest = os.path.join(a.exp, "programs", "manifest.jsonl")
    tasks = [int(t) for t in a.tasks.split(",")]
    example = {t: next(s for s in scenes if s["task"] == t and s["split"] == "val") for t in tasks}

    # 1. readings (one call per task, or the readings.json already in the task's folder)
    def get(t):
        path = os.path.join(a.exp, "programs", f"t{t}", "readings.json")
        if a.reuse_readings and os.path.exists(path):
            d = json.load(open(path))
            return d["readings"], d["raw"]
        return readings_for(example[t], a.model)

    with ThreadPoolExecutor(a.workers) as ex:
        res = dict(zip(tasks, ex.map(get, tasks)))
    jobs = []
    for t in tasks:
        rd, raw = res[t]
        d = os.path.join(a.exp, "programs", f"t{t}")
        os.makedirs(d, exist_ok=True)
        json.dump({"readings": rd, "raw": raw}, open(os.path.join(d, "readings.json"), "w"), indent=1)
        print(f"task {t}: {len(rd)} readings: " + " | ".join(r["name"] for r in rd), flush=True)
        for k, r in enumerate(rd):
            jobs.append((t, k, r))

    # 2. one program per reading
    def write(job):
        t, k, r = job
        prompt = base_prompt(example[t]) + IMPLEMENT_NOTE.format(**r)
        rel = f"programs/t{t}/interp_{k}.py"
        open(os.path.join(a.exp, rel.replace(".py", "_prompt.md")), "w").write(prompt)
        t0 = time.time()
        code = extract_code(call_llm(prompt, a.model, timeout=600))
        open(os.path.join(a.exp, rel), "w").write(code)
        return {"program": rel, "task": t, "role": "candidate", "prompt": "interpretation",
                "reading": r["name"], "example_scene": example[t]["scene_id"], "model": a.model,
                "cli": cli_version(a.model), "seconds": round(time.time() - t0, 1)}

    with ThreadPoolExecutor(a.workers) as ex:
        rows = list(ex.map(write, jobs))
    with open(manifest, "a") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    print(f"added {len(rows)} interpretation programs to {manifest}")


if __name__ == "__main__":
    main()
