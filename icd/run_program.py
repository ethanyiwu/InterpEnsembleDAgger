"""Run a generated program(robot) on LIBERO scenes and record a video per episode.

Example:
  python run_program.py --suite libero_goal --task 8 --program prog.py \
      --scene white_bowl --language "put the black bowl on the plate" --episodes 5 --out runs/demo
"""
import argparse
import json
import os
import time
import traceback

import imageio
import numpy as np
from PIL import Image, ImageDraw

import perturb
import sim
from api import RobotAPI
from primitives import PrimitiveError, Robot

# scene name -> function(bddl_text) -> bddl_text
SCENES = {
    "original": lambda t: t,
    # a white bowl to the right of the plate (free table area)
    "white_bowl": lambda t: perturb.add_object(t, "white_bowl", "white_bowl_region",
                                               (0.08, 0.12, 0.10, 0.14))[0],
}


def caption(frames, top, bottom=None, color=(255, 255, 255)):
    out = []
    for i, f in enumerate(frames):
        im = Image.fromarray(f)
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, im.width, 16], fill=(0, 0, 0))
        d.text((4, 2), top, fill=(255, 255, 255))
        if bottom and i >= len(frames) - 15:
            d.rectangle([0, im.height - 18, im.width, im.height], fill=(0, 0, 0))
            d.text((4, im.height - 16), bottom, fill=color)
        out.append(np.asarray(im))
    return out


def load_program(path):
    ns = {"PrimitiveError": PrimitiveError, "np": np, "math": __import__("math")}
    exec(compile(open(path).read(), path, "exec"), ns)
    return ns["program"]


def run(args):
    os.makedirs(args.out, exist_ok=True)
    env0, task, inits = sim.make_env(args.suite, args.task)
    env0.close()
    base = open(perturb.original_bddl(task)).read()
    text = SCENES[args.scene](base)
    language = args.language or task.language
    text = perturb.set_language(text, language)
    bddl = perturb.write(text, f"{args.suite}_{args.task}_{args.scene}")
    env, _, _ = sim.make_env(args.suite, args.task, render=args.video, bddl_file=bddl, size=args.size)
    program = load_program(args.program)
    results = []
    for ep in range(args.episodes):
        seed = args.seed + ep
        np.random.seed(seed)
        env.reset()
        if args.scene == "original" and not args.random_init:
            env.set_init_state(inits[ep % len(inits)])
        for _ in range(10):
            env.step(np.zeros(7))       # let objects settle
        robot = Robot(env, record=args.video)
        api = RobotAPI(robot, seed=seed)
        status, err = "completed", ""
        t0 = time.time()
        try:
            program(api)
        except PrimitiveError as e:
            status, err = "primitive_error", str(e)
        except Exception as e:  # bug in the generated program
            status, err = "program_error", "".join(traceback.format_exception_only(type(e), e)).strip()
        robot.max_steps += 20          # room to let things settle after the program
        robot.wait(10)
        ok = robot.success()
        rec = {"episode": ep, "seed": seed, "suite": args.suite, "task": args.task, "scene": args.scene,
               "language": language, "success": ok, "status": status, "error": err,
               "silent_failure": (not ok) and status == "completed",
               "trace": api.trace, "steps": robot.steps, "seconds": round(time.time() - t0, 1)}
        if args.video and robot.frames:
            verdict = "SUCCESS" if ok else ("SILENT FAILURE" if rec["silent_failure"] else f"FAIL: {status}")
            frames = caption(robot.frames, language, verdict, (80, 255, 80) if ok else (255, 90, 90))
            path = os.path.join(args.out, f"ep{ep:02d}_{args.scene}_{'ok' if ok else 'fail'}.mp4")
            imageio.mimwrite(path, frames, fps=10, quality=7, macro_block_size=8)
            rec["video"] = path
        results.append(rec)
        print(json.dumps({k: rec[k] for k in ("episode", "success", "status", "silent_failure", "trace")}), flush=True)
    env.close()
    with open(os.path.join(args.out, "results.jsonl"), "a") as f:
        for r in results:
            f.write(json.dumps(r) + "\n")
    n = len(results)
    print(f"{args.scene}: success {sum(r['success'] for r in results)}/{n}, "
          f"silent failures {sum(r['silent_failure'] for r in results)}/{n}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--suite", default="libero_goal")
    p.add_argument("--task", type=int, default=8)
    p.add_argument("--program", required=True)
    p.add_argument("--scene", default="original", choices=list(SCENES))
    p.add_argument("--language", default=None)
    p.add_argument("--episodes", type=int, default=5)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--random_init", action="store_true")
    p.add_argument("--video", action="store_true")
    p.add_argument("--size", type=int, default=256)
    p.add_argument("--out", default="runs/demo")
    run(p.parse_args())
