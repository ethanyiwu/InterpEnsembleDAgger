"""Fig. 1 of the paper: the last frame of two simulator rollouts side by side.

Rollouts come from icd/rollout.py --video on LIBERO-90 scene N65_original_027
("put the red mug on the left plate") with data/gpt/libero_90/programs/t65/P.py (left) and
interp_1.py, the "opposite-viewer left" interpretation (right):

  python make_fig1.py <P.mp4> <interp.mp4> ../fig1_l90_t65_P_vs_interp.png
"""
import sys

import imageio.v2 as imageio
from PIL import Image, ImageDraw, ImageFont

RED, BLUE, INK = (198, 40, 40), (29, 90, 166), (31, 35, 40)
FONT = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def last_frame(path):
    r = imageio.get_reader(path)
    frame = None
    for frame in r:
        pass
    return Image.fromarray(frame)


def main(p_video, i_video, out):
    left, right = last_frame(p_video), last_frame(i_video)
    w, h = left.size
    head, gap = 56, 12
    canvas = Image.new("RGB", (2 * w + gap, h + head), "white")
    canvas.paste(left, (0, head))
    canvas.paste(right, (w + gap, head))
    d = ImageDraw.Draw(canvas)
    font = ImageFont.truetype(FONT, 22)
    for x0, txt, col in ((0, "P and all 10 samples: robot's left (wrong)", RED),
                         (w + gap, "Interpretation program: viewer's left", BLUE)):
        tw = d.textlength(txt, font=font)
        d.text((x0 + (w - tw) / 2, 12), txt, fill=col, font=font)
    canvas.save(out)
    print("wrote", out, canvas.size)


if __name__ == "__main__":
    main(*sys.argv[1:4])
