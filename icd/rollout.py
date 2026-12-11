"""Physical rollouts of scene rows (any family) with optional video -> rollouts.jsonl.

Each scene is rebuilt with ``scenes.realize`` so the video shows exactly the scene
that replay scores. ``--program oracle`` runs the scene's ``correct`` actions, which
checks that the scene is physically doable (reachable, graspable).

  python rollout.py --scenes ../data/gpt/libero_spatial/scenes.jsonl --ids t0_relocation_003 \
      --program ../data/gpt/libero_spatial/programs/t0/P.py --video --out ../rollouts
"""
import argparse
import json
import os
import time
import traceback

import imageio

import scenes as S
from primitives import PrimitiveError
from run_program import caption, load_program


def oracle_program(scene):
    def program(robot):
        objs = {o._name: o for o in robot.objects() + robot.fixtures()}
        for action, name in scene["correct"]:
            getattr(robot, action)(objs[name])
    return program


def run_one(scene, program, video=False, size=256, video_dir=None, tag=""):
    env, make_robot, err = S.realize(scene, render=video, size=size)
    robot, api = make_robot(record=video)
    status, msg, t0 = "completed", "", time.time()
    try:
        program(api)
    except PrimitiveError as e:
        status, msg = "primitive_error", str(e)
    except AssertionError as e:
        status, msg = "assertion", str(e)
    except Exception as e:  # noqa: BLE001  (bug in the generated program)
        status, msg = "program_error", "".join(traceback.format_exception_only(type(e), e)).strip()
    robot.max_steps += 20
    robot.wait(10)
    ok = robot.success()
    rec = {"scene_id": scene["scene_id"], "task": scene["task"], "family": scene["family"],
           "program": tag, "success": ok, "status": status, "error": msg,
           "silent_failure": (not ok) and status == "completed",
           "trace": [[a, n] for a, _, n in api.trace],
           "realize_error_m": round(err, 4), "steps": robot.steps, "seconds": round(time.time() - t0, 1)}
    if video and robot.frames:
        verdict = "SUCCESS" if ok else ("SILENT FAILURE" if rec["silent_failure"] else f"FAIL: {status}")
        frames = caption(robot.frames, scene["instruction"], verdict, (80, 255, 80) if ok else (255, 90, 90))
        os.makedirs(video_dir, exist_ok=True)
        name = os.path.splitext(os.path.basename(tag))[0] if tag else "run"
        path = os.path.join(video_dir, f"{scene['scene_id']}_{name}_{'ok' if ok else 'fail'}.mp4")
        imageio.mimwrite(path, frames, fps=10, quality=7, macro_block_size=8)
        rec["video"] = os.path.relpath(path, os.path.dirname(video_dir))
    env.close()
    return rec


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--scenes", required=True)
    p.add_argument("--ids", default=None, help="comma-separated scene ids")
    p.add_argument("--task", type=int, default=None)
    p.add_argument("--family", default=None)
    p.add_argument("--n", type=int, default=None, help="first n matching scenes")
    p.add_argument("--program", required=True, help="path to a program file, or 'oracle'")
    p.add_argument("--video", action="store_true")
    p.add_argument("--size", type=int, default=256)
    p.add_argument("--out", required=True, help="experiment folder; appends to rollouts.jsonl")
    a = p.parse_args()

    rows = [json.loads(l) for l in open(a.scenes) if l.strip()]
    if a.ids:
        want = a.ids.split(",")
        rows = [r for r in rows if r["scene_id"] in want]
    if a.task is not None:
        rows = [r for r in rows if r["task"] == a.task]
    if a.family:
        rows = [r for r in rows if r["family"] == a.family]
    rows = rows[:a.n] if a.n else rows

    os.makedirs(a.out, exist_ok=True)
    for scene in rows:
        prog = oracle_program(scene) if a.program == "oracle" else load_program(a.program)
        tag = "oracle" if a.program == "oracle" else os.path.relpath(a.program, a.out)
        rec = run_one(scene, prog, a.video, a.size, os.path.join(a.out, "videos"), tag)
        with open(os.path.join(a.out, "rollouts.jsonl"), "a") as f:
            f.write(json.dumps(rec) + "\n")
        print(json.dumps({k: rec[k] for k in ("scene_id", "success", "status", "realize_error_m", "trace")}),
              flush=True)
