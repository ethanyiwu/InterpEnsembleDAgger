"""Run fixed programs on CaP-X Robosuite tasks (privileged, single-turn configs), seed by seed.

CaP-X (Fu et al., ICML 2026) asks a model for new code on every trial. We instead fix a set of
programs per task and run each on the same seeds, so we can see which scenes each program
fails on. Runs inside the CaP-X checkout's venv (see README.md):

  # the prompt the model sees for a task (system + user message of CaP-X's single-turn S tier)
  $CAPX/.venv/bin/python capx_eval.py prompt --task nut_assembly --out prompt.md

  # every program in a folder on seeds 0..29, 48 episodes at a time
  $CAPX/.venv/bin/python capx_eval.py run --task nut_assembly --programs progs/nut_assembly \
      --seeds 0-29 --workers 48 --out results/nut_assembly.jsonl

Each episode runs in its own process (a stuck program cannot block the others) and is killed
after --timeout seconds. CAPX (default third_party/capx) is the CaP-X checkout.
"""
import argparse
import glob
import json
import os
import random
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np

CAPX = os.environ.get("CAPX", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "third_party", "capx"))
CONFIGS = {
    "cube_lifting": "env_configs/cube_lifting/franka_robosuite_cube_lifting_privileged.yaml",
    "cube_stack": "env_configs/cube_stack/franka_robosuite_cube_stack_privileged.yaml",
    "cube_restack": "env_configs/cube_restack/franka_robosuite_cube_restack_privileged.yaml",
    "nut_assembly": "env_configs/nut_assembly/franka_robosuite_nut_assembly_privileged.yaml",
    "spill_wipe": "env_configs/spill_wipe/franka_robosuite_spill_wipe_privileged.yaml",
    "two_arm_lift": "env_configs/two_arm_lift/franka_robosuite_two_arm_lift_privileged.yaml",
    "two_arm_handover": "env_configs/two_arm_handover/two_arm_handover_privileged.yaml",
}
ENV = {"MUJOCO_GL": "egl", "JAX_PLATFORMS": "cpu"}   # set MUJOCO_EGL_DEVICE_ID yourself if needed


def _load(task):
    sys.path.insert(0, CAPX)
    os.chdir(CAPX)
    from capx.envs.configs.instantiate import instantiate
    from capx.envs.configs.loader import DictLoader
    cfg = DictLoader.load([os.path.join(CAPX, CONFIGS[task])])
    return cfg, instantiate


def cmd_prompt(a):
    cfg, instantiate = _load(a.task)
    from capx.envs.runner import _start_api_servers
    procs = _start_api_servers(cfg.get("api_servers"))
    try:
        env = instantiate(cfg["env"])
        obs, _ = env.reset(seed=0)
        system, user = obs["full_prompt"][0]["content"], obs["full_prompt"][1]["content"][0]["text"]
    finally:
        for p in procs:
            p.terminate()
    open(a.out, "w").write(f"{system}\n\n{user}\n")


def seed_scene(env, seed):
    """Make ``seed`` fix the initial scene. CaP-X's reset(seed) only seeds its own RNG, while
    Robosuite places objects with the env's ``rng`` (built unseeded) and with each placement
    sampler's own reference to an RNG (CaP-X's samplers build their own, also unseeded)."""
    np.random.seed(seed)
    random.seed(seed)
    rs = getattr(env.low_level_env, "robosuite_env", None)
    if rs is None:
        return
    rs.rng = np.random.default_rng(seed)
    stack = [getattr(rs, "placement_initializer", None)]
    while stack:
        s = stack.pop()
        if s is None:
            continue
        s.rng = rs.rng
        stack += list(getattr(s, "samplers", {}).values())


def cmd_one(a):
    """One episode; prints one JSON line. Assumes the API servers are already running."""
    cfg, instantiate = _load(a.task)
    code = open(a.program).read()
    t0 = time.time()
    env = instantiate(cfg["env"])
    seed_scene(env, a.seed)
    env.reset(seed=a.seed)
    _, reward, _, _, info = env.step(code)
    print("RESULT " + json.dumps({"reward": float(reward), "task_completed": bool(info.get("task_completed")),
                                  "sandbox_rc": info["sandbox_rc"], "stderr": info["stderr"][-400:],
                                  "seconds": round(time.time() - t0, 1)}))


def seeds_of(spec):
    lo, _, hi = spec.partition("-")
    return list(range(int(lo), int(hi or lo) + 1))


def cmd_run(a):
    cfg, _ = _load(a.task)
    from capx.envs.runner import _start_api_servers
    progs = sorted(glob.glob(os.path.join(os.path.abspath(a.programs), "*.py")))
    out = os.path.abspath(a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    done = set()
    if os.path.exists(out):
        done = {(r["program"], r["seed"]) for r in map(json.loads, open(out))}
    jobs = [(p, s) for p in progs for s in seeds_of(a.seeds) if (os.path.basename(p), s) not in done]
    print(f"{a.task}: {len(progs)} programs, {len(jobs)} episodes to run", flush=True)
    procs = _start_api_servers(cfg.get("api_servers"))
    env = dict(ENV, **os.environ)

    def one(job):
        p, s = job
        row = {"task": a.task, "program": os.path.basename(p), "seed": s}
        try:
            r = subprocess.run([sys.executable, os.path.abspath(__file__), "one", "--task", a.task,
                                "--program", p, "--seed", str(s)], capture_output=True, text=True,
                               timeout=a.timeout, env=env)
            line = next((l for l in r.stdout.splitlines() if l.startswith("RESULT ")), None)
            row.update(json.loads(line[7:]) if line else
                       {"reward": 0.0, "task_completed": False, "sandbox_rc": -2, "stderr": r.stderr[-400:]})
        except subprocess.TimeoutExpired:
            row.update(reward=0.0, task_completed=False, sandbox_rc=-3, stderr=f"timeout {a.timeout}s")
        return row

    try:
        with ThreadPoolExecutor(a.workers) as ex, open(out, "a") as f:
            for row in ex.map(one, jobs):
                f.write(json.dumps(row) + "\n")
                f.flush()
    finally:
        for p in procs:
            p.terminate()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prompt")
    p.add_argument("--task", choices=CONFIGS, required=True)
    p.add_argument("--out", required=True)
    p = sub.add_parser("one")
    p.add_argument("--task", choices=CONFIGS, required=True)
    p.add_argument("--program", required=True)
    p.add_argument("--seed", type=int, required=True)
    p = sub.add_parser("run")
    p.add_argument("--task", choices=CONFIGS, required=True)
    p.add_argument("--programs", required=True)
    p.add_argument("--seeds", default="0-29")
    p.add_argument("--workers", type=int, default=32)
    p.add_argument("--timeout", type=int, default=600)
    p.add_argument("--out", required=True)
    a = ap.parse_args()
    for k in ("out", "programs", "program"):        # _load changes into the CaP-X checkout
        if getattr(a, k, None):
            setattr(a, k, os.path.abspath(getattr(a, k)))
    {"prompt": cmd_prompt, "one": cmd_one, "run": cmd_run}[a.cmd](a)


if __name__ == "__main__":
    main()
