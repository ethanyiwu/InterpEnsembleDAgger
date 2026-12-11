"""Fig. 1: LIBERO-10 task 4 ("put the white mug on the left plate and put the yellow and white mug on
the right plate"), scene L4_original_025. Top row: the deployed program P, whose decisions all ten
sampled programs share on all 75 test scenes. Bottom row: the interpretation program "opposite-facing
observer" (data/gpt/libero_10/programs/t4/interp_1.py). Frames are evenly spaced over each simulator
rollout. Needs LIBERO (third_party/LIBERO) plus imageio and pillow; run from the repository root:

  python paper/figures/src/make_fig1.py
"""
import glob
import json
import os
import subprocess
import sys
import tempfile

import imageio.v2 as imageio
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
ICD = os.path.join(ROOT, "icd")
sys.path.insert(0, ICD)
import replay  # noqa: E402

EXP = os.path.join(ROOT, "data", "gpt", "libero_10")
TASK, SCENE = 4, "L4_original_025"
OUT = os.path.join(ROOT, "paper", "figures", "fig1_l10_t4_filmstrip.png")
RED, BLUE, INK, MUTED = (198, 40, 40), (29, 90, 166), (31, 35, 40), (87, 96, 106)
N_FRAMES, FRAME = 5, 256
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"   # has the → glyph; Noto Sans does not


def pick():
    """The scene, P, and the interpretation program that is correct on the most test scenes; also
    how many test scenes look like the figure (P wrong, all samples agree with P, interpretation right)."""
    scenes = [json.loads(l) for l in open(os.path.join(EXP, "scenes.jsonl"))]
    test = [s for s in scenes if s["task"] == TASK and s["split"] == "test"]
    man = [m for m in map(json.loads, open(os.path.join(EXP, "programs", "manifest.jsonl"))) if m["task"] == TASK]
    load = lambda m: replay.load_program(os.path.join(EXP, m["program"]))  # noqa: E731
    P = next(m for m in man if m["role"] == "P")
    fP, fS = load(P), [load(m) for m in man if m["prompt"] in ("independent", "rewrite")]
    interps = [m for m in man if m["prompt"] == "interpretation"]
    fI = {m["program"]: load(m) for m in interps}
    I = max(interps, key=lambda m: sum(replay.replay_one(fI[m["program"]], s)[3] for s in test))
    good = [s for s in test if not replay.replay_one(fP, s)[3] and replay.replay_one(fI[I["program"]], s)[3]
            and all(replay.replay_one(f, s)[0] == replay.replay_one(fP, s)[0] for f in fS)]
    return next(s for s in scenes if s["scene_id"] == SCENE), P, I, len(good), len(test)


def frames(scene, programs, work):
    """N_FRAMES evenly spaced frames of a LIBERO rollout of each program."""
    path = os.path.join(work, "scene.jsonl")
    open(path, "w").write(json.dumps(scene) + "\n")
    rows = []
    for m in programs:
        out = os.path.join(work, os.path.basename(m["program"])[:-3])
        subprocess.run([sys.executable, "rollout.py", "--scenes", path, "--ids", scene["scene_id"],
                        "--program", os.path.join(EXP, m["program"]), "--video", "--size", "512", "--out", out],
                       cwd=ICD, check=True, capture_output=True)
        reader = imageio.get_reader(glob.glob(os.path.join(out, "videos", "*.mp4"))[0])
        video = [f for f in reader.iter_data()]       # list(reader) asks len(), which is inf for ffmpeg
        idx = [round(i * (len(video) - 1) / (N_FRAMES - 1)) for i in range(N_FRAMES)]
        rows.append([Image.fromarray(video[i]).resize((FRAME, FRAME)) for i in idx])
    return rows


def compose(rows, titles, notes, header, out):
    """Two filmstrips (P above, interpretation below), each with a title and an action summary."""
    gap, top, title_h, note_h = 6, 40, 30, 26
    row_h = title_h + FRAME + note_h
    width = N_FRAMES * FRAME + (N_FRAMES - 1) * gap
    canvas = Image.new("RGB", (width, top + 2 * row_h + 8), "white")
    d = ImageDraw.Draw(canvas)
    d.text((4, 6), header, fill=INK, font=ImageFont.truetype(BOLD, 20))
    for r, (imgs, title, note, col) in enumerate(zip(rows, titles, notes, (RED, BLUE))):
        y0 = top + r * row_h
        d.text((4, y0 + 2), title, fill=col, font=ImageFont.truetype(BOLD, 18))
        for i, img in enumerate(imgs):
            canvas.paste(img, (i * (FRAME + gap), y0 + title_h))
        d.text((4, y0 + title_h + FRAME + 3), note, fill=MUTED, font=ImageFont.truetype(REG, 15))
    canvas.save(out)


def main():
    scene, P, I, n_good, n_test = pick()
    with tempfile.TemporaryDirectory() as work:
        rows = frames(scene, (P, I), work)
    compose(rows,
            ["P and all 10 sampled programs: left and right in the robot's frame (silent failure)",
             "Interpretation program: left and right as seen by an observer facing the robot (success)"],
            ["white mug → camera's right plate,  yellow and white mug → camera's left plate",
             "white mug → camera's left plate,  yellow and white mug → camera's right plate"],
            f'"{scene["instruction"]}"', OUT)
    print("wrote", OUT, f"({n_good} of {n_test} test scenes look like this)")


if __name__ == "__main__":
    main()
