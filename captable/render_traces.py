"""Execute action traces on one recorded CaP tabletop scene and save a camera image after each.

Runs in the simulator's own venv, from third_party/cap_tabletop (sim.py loads its URDFs
relative to the working directory):

  .venv/bin/python ../../captable/render_traces.py --scenes ../../data/gpt/cap_tabletop/scenes.jsonl \
      --id C1_test_003 --traces traces.json --out out_dir

traces.json: {"<name>": [["grasp", "red_block"], ["place_on", "gray_bowl"], ...], ...}.
Each trace starts from the same initial scene (the recording seed). The simulator's front camera
(it faces the robot) records frames during the motion (8 per simulated second); --frames N saves N
of them, evenly spaced from the first to the last, as <out>/<name>_<i>.png.
"""
import argparse
import json
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.getcwd())
from record import sample_objects  # noqa: E402
from sim import PickPlaceEnv  # noqa: E402


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--scenes", required=True)
    p.add_argument("--id", required=True)
    p.add_argument("--traces", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--frames", type=int, default=5)
    a = p.parse_args()
    scene = next(s for s in map(json.loads, open(a.scenes)) if s["scene_id"] == a.id)
    k = int(scene["source"].split("_")[1])                 # recording seed (scene ids are C_<seed>)
    os.makedirs(a.out, exist_ok=True)
    env = PickPlaceEnv(render=True, high_res=True)
    for name, trace in json.load(open(a.traces)).items():
        np.random.seed(k)
        env.reset(sample_objects(np.random.default_rng(k), k))
        frames = [env.get_camera_image()]
        for (_, src), (_, dst) in zip(trace[::2], trace[1::2]):
            env.step({"pick": env.get_obj_pos(src.replace("_", " "))[:2],
                      "place": env.get_obj_pos(dst.replace("_", " "))[:2]})
        frames += env.cache_video + [env.get_camera_image()]
        for i, j in enumerate(np.linspace(0, len(frames) - 1, a.frames).round().astype(int)):
            Image.fromarray(np.asarray(frames[j], dtype=np.uint8)).save(os.path.join(a.out, f"{name}_{i}.png"))
        print("wrote", name, len(frames), "frames", flush=True)


if __name__ == "__main__":
    main()
