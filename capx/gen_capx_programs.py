"""Ask codex for N independent programs per CaP-X task, from the exported CaP-X prompt.

  python gen_capx_programs.py --prompts ../results/capx_pilot/prompts --out ../results/capx_pilot/programs \
      --tasks nut_assembly,cube_restack --n 10

Writes <out>/<task>/p<k>.py and <out>/manifest.jsonl (one row per program).
"""
import argparse
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "icd"))
from generate import call_llm, extract_code  # noqa: E402


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--prompts", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--tasks", required=True)
    p.add_argument("--n", type=int, default=10)
    p.add_argument("--model", default="gpt-6.1-sol")
    p.add_argument("--workers", type=int, default=8)
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    jobs =[(t, k) for t in a.tasks.split(",") for k in range(a.n)
            if not os.path.exists(os.path.join(a.out, t, f"p{k:02d}.py"))]

    def ask(job):
        t, k = job
        prompt = open(os.path.join(a.prompts, f"{t}.md")).read()
        t0 = time.time()
        code = extract_code(call_llm(prompt, a.model, timeout=600))
        os.makedirs(os.path.join(a.out, t), exist_ok=True)
        open(os.path.join(a.out, t, f"p{k:02d}.py"), "w").write(code)
        return {"task": t, "program": f"p{k:02d}.py", "model": a.model, "seconds": round(time.time() - t0, 1)}

    with ThreadPoolExecutor(a.workers) as ex, open(os.path.join(a.out, "manifest.jsonl"), "a") as f:
        for row in ex.map(ask, jobs):
            f.write(json.dumps(row) + "\n")
            print(json.dumps(row), flush=True)


if __name__ == "__main__":
    main()
