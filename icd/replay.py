"""Replay programs on scene rows without physics -> decisions.jsonl.

A fake robot stands in for ``api.RobotAPI``. It shows the program the same objects
in the same shuffled order as the simulator would (same seed, same RNG calls), and
``grasp`` / ``place_on`` only record which object was chosen. Nothing moves.

Needs only numpy (no LIBERO), so it runs anywhere:

  python replay.py --exp ../data/gpt/libero_spatial
    reads  <exp>/scenes.jsonl and <exp>/programs/manifest.jsonl
    writes <exp>/decisions.jsonl (overwritten)

manifest.jsonl has one row per program:
  {"program": "programs/t0/P.py", "task": 0, "role": "P", "prompt": "P", ...}
role is P, P_assert or candidate; prompt is P, P_assert, independent or rewrite.
"""
import argparse
import inspect
import json
import math
import os
import signal
import sys
import threading
import time
import traceback
import zlib

import numpy as np

TIMEOUT_S = 2

# Same tables as api.py, copied so this file does not import the simulator stack.
CATALOG = {
    "akita_black_bowl": ("bowl", "black bowl"), "white_bowl": ("bowl", "white bowl"),
    "plate": ("plate", "plate"), "cookies": ("cookie_box", "cookie box"),
    "glazed_rim_porcelain_ramekin": ("ramekin", "ramekin"),
}
NO_PLACE_FIXTURES = {"wine_rack"}


class PrimitiveError(Exception):
    pass


class Obj:
    """Same fields and repr as api.Obj."""
    __slots__ = ("category", "description", "pos", "size", "_name")

    def __init__(self, category, description, pos, size, _name):
        self.category, self.description = category, description
        self.pos, self.size, self._name = tuple(pos), tuple(size), _name

    def __repr__(self):
        p = ", ".join(f"{v:.3f}" for v in self.pos)
        return f"Obj({self.description!r}, pos=({p}))"

    def __eq__(self, other):
        return isinstance(other, Obj) and self._name == other._name

    def __hash__(self):
        return hash(self._name)


def _noisy(o, rng, std):
    pos = list(o["pos"])
    pos[0] = round(pos[0] + float(rng.normal(0, std)), 4)
    pos[1] = round(pos[1] + float(rng.normal(0, std)), 4)
    return dict(o, pos=pos)


# Realistic RGB-D perception noise (scale 1.0 = default; all values in metres).
CAMERA = (0.659, 0.0, 1.61)      # LIBERO agentview camera
REALISTIC = {
    "bias": 0.01,                # per-scene calibration offset per axis, shared by every observation
    "obj_at_1m": 0.015,          # per-object std per axis at 1 m from the camera, grows linearly
    "outlier_p": 0.03, "outlier": 0.06,   # occasional large error (occlusion, bad mask)
    "miss_p": 0.02,              # object missing from the detection list
}


STRESS = {
    "merge_gap": 0.03, "merge_p": 0.5,    # two same-category objects whose edges are this close: merged
    "dark_bias": 0.02,                    # dark objects: depth pushed away from the camera
    "ghost_p": 0.01, "ghost_spread": 0.15,  # a phantom detection near a real object
    "occluded_mult": 2.0,                 # error multiplier for objects hidden behind another
}


def _occluded(o, scene):
    """Another object sits between ``o`` and the camera (camera looks along -x)."""
    ox, oy = o["pos"][:2]
    for q in scene["objects"]:
        if q is o:
            continue
        qx, qy = q["pos"][:2]
        if qx > ox and abs(qy - oy) < (o["size"][1] + q["size"][1]) / 2:
            return True
    return False


def realistic_observation(scene, seed_shared, seed_obs, scale=1.0, stress=False):
    """The scene as a noisy RGB-D pipeline would report it. The calibration bias comes from
    ``seed_shared`` (same camera for all observations of the scene); everything else from
    ``seed_obs`` (one draw per observation)."""
    rb, ro = np.random.default_rng(seed_shared), np.random.default_rng(seed_obs)
    bias = rb.normal(0, REALISTIC["bias"] * scale, 2)

    def obs(o):
        if ro.random() < REALISTIC["miss_p"] * min(scale, 1 / REALISTIC["miss_p"]):
            return None
        d = float(np.linalg.norm(np.asarray(o["pos"]) - np.asarray(CAMERA)))
        std = REALISTIC["obj_at_1m"] * scale * d
        if stress and o in scene["objects"] and _occluded(o, scene):
            std *= STRESS["occluded_mult"]
        err = ro.normal(0, std, 2)
        if stress and "black" in o.get("description", ""):
            ray = np.asarray(o["pos"][:2]) - np.asarray(CAMERA[:2])
            err += STRESS["dark_bias"] * ray / max(np.linalg.norm(ray), 1e-9)
        if ro.random() < REALISTIC["outlier_p"] * min(scale, 1 / REALISTIC["outlier_p"]):
            err += ro.normal(0, REALISTIC["outlier"] * scale, 2)
        pos = list(o["pos"])
        pos[0] = round(pos[0] + float(bias[0] + err[0]), 4)
        pos[1] = round(pos[1] + float(bias[1] + err[1]), 4)
        return dict(o, pos=pos)

    objs = [x for x in (obs(o) for o in scene["objects"]) if x is not None]
    fix = [x for x in (obs(o) for o in scene.get("fixtures", [])) if x is not None]
    if stress:
        objs = _merge_and_ghost(objs, scene, ro)
    return dict(scene, objects=objs, fixtures=fix)


def _gap(a, b):
    """Edge-to-edge distance between two footprints (0 if they overlap)."""
    d = np.abs(np.subtract(a["pos"][:2], b["pos"][:2])) - (np.asarray(a["size"][:2]) + np.asarray(b["size"][:2])) / 2
    return float(np.linalg.norm(np.maximum(d, 0)))


def _merge_and_ghost(objs, scene, ro):
    true = {o["id"]: o for o in scene["objects"]}
    out, used = [], set()
    for i, a in enumerate(objs):
        if a["id"] in used:
            continue
        for b in objs[i + 1:]:
            if (b["id"] not in used and a["category"] == b["category"]
                    and _gap(true[a["id"]], true[b["id"]]) < STRESS["merge_gap"]
                    and ro.random() < STRESS["merge_p"]):
                keep = a if ro.random() < 0.5 else b     # the detection is credited to one of them
                mid = [(a["pos"][k] + b["pos"][k]) / 2 for k in (0, 1)] + [a["pos"][2]]
                a = dict(keep, pos=[round(v, 4) for v in mid])
                used.add(b["id"])
                break
        used.add(a["id"])
        out.append(a)
    if ro.random() < STRESS["ghost_p"] and out:
        src = out[int(ro.integers(len(out)))]
        off = ro.normal(0, STRESS["ghost_spread"], 2)
        out.append(dict(src, id="ghost_1",
                        pos=[round(src["pos"][0] + off[0], 4), round(src["pos"][1] + off[1], 4), src["pos"][2]]))
    return out


def noise_seed(scene, program_index, mode, base=0):
    """shared: one observation per scene (all programs see the same noisy positions);
    independent: each program gets its own observation (e.g. another frame or view)."""
    k = zlib.crc32(scene["scene_id"].encode())
    return [base, k] if mode == "shared" else [base, k, program_index]


class ReplayRobot:
    def __init__(self, scene, noise=0.0, noise_seed=None, realistic=None):
        """noise: std (m) of Gaussian perception noise added to every x and y the program
        sees (objects and fixtures). Scoring always uses the true scene."""
        self._rng = np.random.default_rng(scene.get("seed", 0))
        if realistic is not None:          # (scale, shared seed, observation seed)
            scene = realistic_observation(scene, realistic[1], realistic[2], realistic[0],
                                          realistic[3] if len(realistic) > 3 else False)
        elif noise > 0:
            nr = np.random.default_rng(noise_seed)
            scene = dict(scene, objects=[_noisy(o, nr, noise) for o in scene["objects"]],
                         fixtures=[_noisy(o, nr, noise) for o in scene.get("fixtures", [])])
        self._objs = [Obj(o["category"], o["description"], o["pos"], o["size"], o["id"])
                      for o in scene["objects"]]
        self._fix = [Obj(o["category"], o["description"], o["pos"], o["size"], o["id"])
                     for o in scene.get("fixtures", [])]
        self._fix_ids = {o._name for o in self._fix}
        self._grip = tuple(scene["gripper"])
        self._regions = scene.get("regions", [])
        self._goal_regions = {p[1] for p in scene.get("correct", []) if p[0] == "place_at"}
        self.held = None
        self.trace = []
        self.raw = []            # [(action, Obj or (x, y))] for describing a plan to an expert

    def objects(self):
        order = self._rng.permutation(len(self._objs))   # same RNG call as RobotAPI.objects()
        return [self._objs[i] for i in order]

    def fixtures(self):
        return list(self._fix)

    def gripper_pos(self):
        return self._grip

    def grasp(self, obj):
        self.trace.append(["grasp", obj._name])
        self.raw.append(("grasp", obj))
        if obj._name in self._fix_ids:
            raise PrimitiveError(f"cannot grasp {obj.description}")
        self.held = obj._name

    def place_at(self, x, y):
        """Label the placement by the goal region it lands in, else by a 10 cm table cell, so
        that two programs agree when they put the object in the same place."""
        x, y = float(x), float(y)
        self.raw.append(("place_at", (round(x, 3), round(y, 3))))
        label = f"table@{round(x / 0.1)},{round(y / 0.1)}"
        for r in self._regions:
            if r["name"] in self._goal_regions and all(
                    abs(v - c) <= h for v, c, h in zip((x, y), r["center"], r["half"])):
                label = r["name"]
        self.trace.append(["place_at", label])
        if self.held is None:
            raise PrimitiveError("place called with empty gripper")
        self.held = None

    def place_on(self, obj):
        self.trace.append(["place_on", obj._name])
        self.raw.append(("place_on", obj))
        if self.held is None:
            raise PrimitiveError("place called with empty gripper")
        if obj.category in NO_PLACE_FIXTURES:
            raise PrimitiveError(f"cannot place on {obj.description}")
        self.held = None


def load_program(path):
    ns = {"PrimitiveError": PrimitiveError, "np": np, "math": math}
    exec(compile(open(path).read(), path, "exec"), ns)
    return ns["program"]


class _Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise _Timeout(f"timed out after {TIMEOUT_S}s")


def _thread_timeout(program):
    """TIMEOUT_S for a worker thread, where SIGALRM cannot reach: a trace on the program's own
    frames raises _Timeout once this thread has used TIMEOUT_S of CPU time, so time spent
    waiting for the GIL does not count. It raises only on line events outside generator frames:
    raised while a generator is being closed, the exception would be ignored, and a trace
    function that raises is removed."""
    fname, end = program.__code__.co_filename, time.thread_time() + TIMEOUT_S

    def local(frame, event, arg):
        if (event == "line" and not frame.f_code.co_flags & inspect.CO_GENERATOR
                and time.thread_time() > end):
            raise _Timeout(f"timed out after {TIMEOUT_S}s")
        return local

    return lambda frame, event, arg: local if frame.f_code.co_filename == fname else None


def replay_one(program, scene, noise=0.0, seed=None, realistic=None, want_raw=False):
    robot = ReplayRobot(scene, noise, seed, realistic)
    status, err = "completed", ""
    main = threading.current_thread() is threading.main_thread()   # signals only work there
    if main:
        signal.signal(signal.SIGALRM, _alarm)
        signal.setitimer(signal.ITIMER_REAL, TIMEOUT_S)
    else:
        old_trace = sys.gettrace()
        sys.settrace(_thread_timeout(program))
    try:
        program(robot)
    except AssertionError as e:
        status, err = "assertion", str(e) or "AssertionError"
    except BaseException as e:  # noqa: BLE001  (any bug in the program, incl. timeouts)
        if isinstance(e, KeyboardInterrupt):
            raise
        status, err = "program_error", "".join(traceback.format_exception_only(type(e), e)).strip()
    finally:
        if main:
            signal.setitimer(signal.ITIMER_REAL, 0)
        else:
            sys.settrace(old_trace)
    trace = canonical(robot.trace)
    ok = status == "completed" and trace == canonical(scene["correct"])
    if want_raw:
        return trace, status, err, ok, robot.raw
    return trace, status, err, ok


def canonical(trace):
    """Order-insensitive form: (grasp, place) pairs sorted; a dangling action stays at the end."""
    pairs = [trace[i:i + 2] for i in range(0, len(trace) - 1, 2)
             if trace[i][0] == "grasp" and trace[i + 1][0] != "grasp"]
    if sum(len(p) for p in pairs) != len(trace):
        return [list(a) for a in trace]          # irregular sequence: keep as is
    return [list(a) for p in sorted(pairs, key=lambda p: (p[0][1], p[1][1])) for a in p]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--exp", required=True)
    p.add_argument("--scenes", default=None, help="default: <exp>/scenes.jsonl")
    p.add_argument("--manifest", default=None, help="default: <exp>/programs/manifest.jsonl")
    p.add_argument("--out", default=None, help="default: <exp>/decisions.jsonl")
    p.add_argument("--noise", type=float, default=0.0, help="perception noise std in metres (x, y)")
    p.add_argument("--noise-mode", choices=["shared", "independent"], default="shared")
    p.add_argument("--noise-seed", type=int, default=0)
    p.add_argument("--stress", action="store_true", help="add extreme cases to --realistic")
    p.add_argument("--val-shared", action="store_true",
                   help="val scenes always use one shared observation (offline filtering)")
    p.add_argument("--realistic", type=float, default=None,
                   help="realistic RGB-D noise at this scale (1.0 = default model); overrides --noise")
    a = p.parse_args()
    scenes = [json.loads(l) for l in open(a.scenes or os.path.join(a.exp, "scenes.jsonl")) if l.strip()]
    progs = [json.loads(l) for l in open(a.manifest or os.path.join(a.exp, "programs", "manifest.jsonl"))
             if l.strip()]
    out = a.out or os.path.join(a.exp, "decisions.jsonl")
    n = 0
    with open(out, "w") as f:
        for pi, m in enumerate(progs):
            try:
                program = load_program(os.path.join(a.exp, m["program"]))
            except Exception as e:  # noqa: BLE001  (does not even compile/define program)
                program, load_err = None, "".join(traceback.format_exception_only(type(e), e)).strip()
            for s in scenes:
                if s["task"] != m["task"]:
                    continue
                if program is None:
                    trace, status, err, ok = [], "program_error", load_err, False
                else:
                    mode = "shared" if (a.val_shared and s["split"] == "val") else a.noise_mode
                    seed = noise_seed(s, pi, mode, a.noise_seed)
                    real = None
                    if a.realistic is not None:
                        real = (a.realistic, noise_seed(s, 0, "shared", a.noise_seed), seed, a.stress)
                    trace, status, err, ok = replay_one(program, s, a.noise, seed, real)
                f.write(json.dumps({"scene_id": s["scene_id"], "task": s["task"], "family": s["family"],
                                    "split": s["split"], "program": m["program"], "role": m["role"],
                                    "prompt": m["prompt"], "trace": trace, "status": status,
                                    "error": err, "correct": ok}) + "\n")
                n += 1
    print(f"wrote {n} decisions for {len(progs)} programs to {out}")


if __name__ == "__main__":
    main()
