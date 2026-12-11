#!/usr/bin/env python3
"""Fig. 2 of the paper: four-row ladder of the compared methods -> ../fig2_method_ladder.svg.

Adapted from slides/figs/gen_ladder.py: adds the AskFirst row, uses the method colours of
Fig. 3 (dataviz reference palette, validated), and the pool notation of Sec. IV."""

W, H = 2000, 1195
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fig2_method_ladder.svg")

# Method colours: strokes = reference categorical palette (same as Fig. 3), text = darker step
# of the same hue so labels keep >= 4.5:1 contrast on the white surface.
BROWN, BROWN_W = "#b4461b", "#eb6834"      # Naive DAgger (orange)
GREEN, GREEN_W = "#127a55", "#1baf7a"      # EnsembleDAgger (aqua)
GOLD, GOLD_W = "#8a5d00", "#eda100"        # AskFirst (yellow)
BLUE, BLUE_W = "#1d5aa6", "#2a78d6"        # InterpEnsembleDAgger (blue)
INK, TEXT, MUTED = "#243545", "#1b2734", "#435466"
OLD_STROKE, OLD_TEXT = "#8a95a1", "#4b5a69"   # parts carried over from the row above

# Columns (x ranges)
POOL = (310, 600)
REPLAY = (665, 945)
AGREE = (1025, 1215)
QUERY = (995, 1245)
STORE = (655, 955)
ROBOT = (1280, 1450)
ENV = (1500, 1670)
REPAIR = (970, 1270)
NOTE_X = 1710
RET_X = 628          # x of the dashed return wire between pool and store

ROWS = [80, 355, 630, 905]
ROW_H = 275


def cx(c):
    v = (c[0] + c[1]) / 2
    return int(v) if v == int(v) else v


def box(c, y, h, color, rx=10, extra=""):
    return (f'    <rect x="{c[0]}" y="{y}" width="{c[1]-c[0]}" height="{h}" rx="{rx}" '
            f'fill="#fdfdfd" stroke="{color}" stroke-width="2.6"{extra}/>')


def text(x, y, s, size=24, color=TEXT, weight=None, anchor="middle", style=None):
    attrs = [f'x="{x}"', f'y="{y}"', f'font-size="{size}"', f'fill="{color}"']
    if weight:
        attrs.append(f'font-weight="{weight}"')
    if anchor != "start":
        attrs.append(f'text-anchor="{anchor}"')
    if style:
        attrs.append(f'font-style="{style}"')
    return f'    <text {" ".join(attrs)}>{s}</text>'


def wire(d, color, marker, dashed=False, width=2.8):
    dash = ' stroke-dasharray="9 7" stroke-linecap="round"' if dashed else ""
    return (f'    <path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
            f'stroke-linejoin="round"{dash} marker-end="url(#{marker})"/>')


def sub(s, math=False):
    st = ' font-style="italic"' if math else ""
    return f'<tspan font-size="20" dy="7"{st}>{s}</tspan>'


I = lambda s: f'<tspan font-style="italic">{s}</tspan>'
S_SAMPLES = f'+ {I("S")}{sub(1)}<tspan dy="-7">…</tspan>{I("S")}{sub(10)}'
I_SAMPLES = f'+ {I("I")}{sub(1)}<tspan dy="-7">…</tspan>{I("I")}{sub("k", math=True)}'

out = []
A = out.append

A(f'''<svg xmlns="http://www.w3.org/2000/svg"
     width="7in" height="{7*H/W:.4f}in" viewBox="0 0 {W} {H}"
     role="img" aria-labelledby="figure-title figure-description"
     font-family="Arial, Helvetica, sans-serif" font-size="24" fill="{TEXT}">
  <title id="figure-title">Ladder of the four compared methods</title>
  <desc id="figure-description">
    Three rows share one pipeline: program pool, rehearse, decide, act.
    Naive DAgger runs program P on the robot and lets the LLM rewrite P
    after a failure. EnsembleDAgger adds ten sampled programs, replays them
    before acting, queries the expert when the plans disagree, and also
    stores failures as negative labels.
    AskFirst asks the user once, before deployment, to pick one of the listed
    interpretations, and deploys that program alone.
    InterpEnsembleDAgger adds one program per interpretation of the instruction to
    the same pool, so the programs disagree exactly where the instruction
    is ambiguous.
  </desc>
  <defs>''')
for name, col in [("ink", INK), ("old", OLD_STROKE), ("brown", BROWN_W),
                  ("green", GREEN_W), ("gold", GOLD_W), ("blue", BLUE_W)]:
    A(f'''    <marker id="arrow-{name}" viewBox="0 0 12 12" markerWidth="12" markerHeight="12"
            markerUnits="userSpaceOnUse" refX="12" refY="6" orient="auto">
      <path d="M0 0.5 L12 6 L0 11.5 Z" fill="{col}"/>
    </marker>''')
A('  </defs>')
A(f'  <rect width="{W}" height="{H}" fill="#fdfdfd"/>')

# ---- column header ---------------------------------------------------------
A('  <g font-size="22" fill="#435466" text-anchor="middle" letter-spacing="0.5">')
A(text(cx(POOL), 52, "Program pool", 22, MUTED))
A(text(cx(REPLAY), 52, "Rehearse", 22, MUTED))
A(text(cx(AGREE), 52, "Decide", 22, MUTED))
A(text(cx((ROBOT[0], ENV[1])), 52, "Act", 22, MUTED))
A('  </g>')
A(f'  <path d="M{POOL[0]} 66 H{ENV[1]}" stroke="#c9d1d9" stroke-width="1.5"/>')
for y in ROWS[1:]:
    A(f'  <path d="M30 {y} H{W-30}" stroke="#d9dfe5" stroke-width="1.5"/>')


def row_common(y0, c_old, c_new, new_box, new_wire, old_wire, new_marker, old_marker, pool_lines):
    """Rows 2 and 3: full pipeline. c_* are text colours, *_box stroke colours."""
    ym, yl = y0 + 70, y0 + 185
    # boxes
    A(box(POOL, y0 + 20, 100, OLD_STROKE))
    A(box(REPLAY, y0 + 38, 64, new_box))
    A(box(AGREE, y0 + 38, 64, new_box))
    A(box(ROBOT, y0 + 38, 64, OLD_STROKE))
    A(box(ENV, y0 + 38, 64, OLD_STROKE))
    A(box(QUERY, y0 + 142, 86, new_box))
    A(box(STORE, y0 + 142, 86, new_box))
    # wires
    A(wire(f"M{POOL[1]} {y0+64} H{REPLAY[0]}", new_wire, new_marker))
    A(wire(f"M{REPLAY[1]} {ym} H{AGREE[0]}", new_wire, new_marker))
    A(wire(f"M{AGREE[1]} {ym} H{ROBOT[0]}", new_wire, new_marker))
    A(wire(f"M{ROBOT[1]} {ym} H{ENV[0]}", old_wire, old_marker))
    A(wire(f"M{cx(AGREE)} {y0+102} V{y0+142}", new_wire, new_marker))
    A(wire(f"M{QUERY[0]} {yl} H{STORE[1]}", new_wire, new_marker))
    A(wire(f"M{STORE[0]} {yl} H{RET_X} V{y0+106} H{POOL[1]}", new_wire, new_marker, dashed=True))
    A(wire(f"M{QUERY[1]} {yl} H{cx(ROBOT)} V{y0+102}", new_wire, new_marker))
    A(wire(f"M{cx(ENV)} {y0+102} V{y0+250} H{cx(STORE)} V{y0+228}", OLD_STROKE, "arrow-old", dashed=True))
    A(text(cx(ENV) + 12, y0 + 150, "on failure", 20, OLD_TEXT, anchor="start"))
    A(text(cx(ROBOT) + 12, y0 + 150, "expert plan", 20, c_new, anchor="start"))
    # labels
    A(text(cx((AGREE[1], ROBOT[0])), ym - 12, "yes", 20, c_new))
    A(text(cx(AGREE) + 22, y0 + 130, "no", 20, c_new, anchor="start"))
    A(text(cx(REPLAY), ym + 9, "Replay all programs", 24, c_new, "700"))
    A(text(cx(REPLAY), y0 + 128, "no robot motion, milliseconds", 20, c_new))
    A(text(cx(AGREE), ym + 9, "Plans agree?", 24, c_new, "700"))
    A(text(cx(ROBOT), ym + 9, "Robot acts", 24, c_old, "700"))
    A(text(cx(ENV), ym + 9, "Environment", 24, c_old, "700"))
    A(text(cx(QUERY), yl + 9, "Query the expert", 24, c_new, "700"))
    A(text(cx(STORE), yl - 21, "Store label or failure", 22, c_new, "700"))
    A(text(cx(STORE), yl + 4, "drop programs that", 22, c_new))
    A(text(cx(STORE), yl + 29, "contradict them", 22, c_new))
    for (dy, s, col, w) in pool_lines:
        A(text(cx(POOL), y0 + dy, s, 28, col, w))


# ---- Row 1: Naive DAgger ----------------------------------------------------
y0 = ROWS[0]
ym, yl = y0 + 70, y0 + 185
A('  <g>')
A(text(30, y0 + 62, "Naive DAgger", 30, BROWN, "700", anchor="start"))
A(text(30, y0 + 94, "learns after failing", 24, BROWN, anchor="start"))
A(box(POOL, y0 + 20, 100, BROWN_W))
A(box(ROBOT, y0 + 38, 64, BROWN_W))
A(box(ENV, y0 + 38, 64, BROWN_W))
A(box(REPAIR, y0 + 142, 86, BROWN_W))
A(wire(f"M{POOL[1]} {ym} H{ROBOT[0]}", BROWN_W, "arrow-brown"))
A(wire(f"M{ROBOT[1]} {ym} H{ENV[0]}", BROWN_W, "arrow-brown"))
A(wire(f"M{cx(ENV)} {y0+102} V{yl} H{REPAIR[1]}", BROWN_W, "arrow-brown", dashed=True))
A(wire(f"M{REPAIR[0]} {yl} H{RET_X} V{y0+106} H{POOL[1]}", BROWN_W, "arrow-brown", dashed=True))
A(text(cx(POOL), ym + 10, I("P"), 30, BROWN))
A(text(cx(ROBOT), ym + 9, "Robot acts", 24, BROWN, "700"))
A(text(cx(ENV), ym + 9, "Environment", 24, BROWN, "700"))
A(text(cx(REPAIR), yl - 5, f"LLM rewrites {I('P')}", 22, BROWN))
A(text(cx(REPAIR), yl + 22, "from the failure report", 22, BROWN))
A(text(cx(ENV) + 12, y0 + 150, "on failure", 20, BROWN, anchor="start"))
A(text(NOTE_X, ym - 4, "never queries; learns", 22, MUTED, anchor="start"))
A(text(NOTE_X, ym + 24, "only from failures", 22, MUTED, anchor="start"))
A('  </g>')

# ---- Row 2: EnsembleDAgger --------------------------------------------------
y0 = ROWS[1]
ym = y0 + 70
A('  <g>')
A(text(30, y0 + 62, "EnsembleDAgger", 30, GREEN, "700", anchor="start"))
A(text(30, y0 + 94, "+ query before acting", 24, GREEN, anchor="start"))
row_common(y0, OLD_TEXT, GREEN, GREEN_W, GREEN_W, OLD_STROKE, "arrow-green", "arrow-old",
           [(80, f'<tspan fill="{OLD_TEXT}">{I("P")}</tspan> {S_SAMPLES}', GREEN, None)])
A(text(cx(POOL), y0 + 148, f"5 samples + 5 rewrites of {I('P')}", 22, GREEN))
A(text(NOTE_X, ym - 4, "a shared error is caught", 22, MUTED, anchor="start"))
A(text(NOTE_X, ym + 24, "only after it fails", 22, MUTED, anchor="start"))
A('  </g>')

# ---- Row 3: AskFirst --------------------------------------------------------
y0 = ROWS[2]
ym, yl = y0 + 70, y0 + 185
A('  <g>')
A(text(30, y0 + 62, "AskFirst", 30, GOLD, "700", anchor="start"))
A(text(30, y0 + 94, "asks once, up front", 24, GOLD, anchor="start"))
A(box(POOL, y0 + 20, 100, GOLD_W))
A(box(REPLAY, y0 + 38, 64, GOLD_W))
A(box(ROBOT, y0 + 38, 64, OLD_STROKE))
A(box(ENV, y0 + 38, 64, OLD_STROKE))
A(box(REPAIR, y0 + 142, 86, GOLD_W))
A(wire(f"M{POOL[1]} {ym} H{REPLAY[0]}", GOLD_W, "arrow-gold"))
A(wire(f"M{REPLAY[1]} {ym} H{ROBOT[0]}", GOLD_W, "arrow-gold"))
A(wire(f"M{ROBOT[1]} {ym} H{ENV[0]}", OLD_STROKE, "arrow-old"))
A(wire(f"M{cx(ENV)} {y0+102} V{yl} H{REPAIR[1]}", OLD_STROKE, "arrow-old", dashed=True))
A(wire(f"M{REPAIR[0]} {yl} H{RET_X} V{y0+106} H{POOL[1]}", GOLD_W, "arrow-gold", dashed=True))
A(text(cx(POOL), y0 + 62, f'{I("I")}{sub(1)}<tspan dy="-7">…</tspan>{I("I")}{sub("k", math=True)}', 28, OLD_TEXT))
A(text(cx(POOL), y0 + 100, f'user picks {I("I")}<tspan font-size="20" dy="-10">*</tspan>', 26, GOLD, "700"))
A(text(cx(POOL), y0 + 148, "one query per task,", 22, GOLD))
A(text(cx(POOL), y0 + 174, "before deployment", 22, GOLD))
A(text(cx(REPLAY), ym + 9, f'Run {I("I")}<tspan font-size="18" dy="-10">*</tspan><tspan dy="10"> only</tspan>', 24, GOLD, "700"))
A(text(cx(ROBOT), ym + 9, "Robot acts", 24, OLD_TEXT, "700"))
A(text(cx(ENV), ym + 9, "Environment", 24, OLD_TEXT, "700"))
A(text(cx(REPAIR), yl - 5, "Store the failure;", 22, GOLD))
A(text(cx(REPAIR), yl + 22, "LLM writes a new program", 22, GOLD))
A(text(cx(ENV) + 12, y0 + 150, "on failure", 20, OLD_TEXT, anchor="start"))
A(text(NOTE_X, ym - 4, "one interpretation must", 22, MUTED, anchor="start"))
A(text(NOTE_X, ym + 24, "serve every scene", 22, MUTED, anchor="start"))
A('  </g>')

# ---- Row 4: Ours ------------------------------------------------------------
y0 = ROWS[3]
ym = y0 + 70
A('  <g>')
A(text(30, y0 + 50, "InterpEnsemble", 30, BLUE, "700", anchor="start"))
A(text(30, y0 + 84, "DAgger", 30, BLUE, "700", anchor="start"))
A(text(30, y0 + 120, "+ one program", 24, BLUE, anchor="start"))
A(text(30, y0 + 148, "per interpretation", 24, BLUE, anchor="start"))
row_common(y0, OLD_TEXT, OLD_TEXT, OLD_STROKE, OLD_STROKE, OLD_STROKE, "arrow-old", "arrow-old",
           [(62, f'{I("P")} {S_SAMPLES}', OLD_TEXT, None),
            (100, I_SAMPLES, BLUE, "700")])
A(text(cx(POOL), y0 + 148, "LLM lists interpretations,", 22, BLUE))
A(text(cx(POOL), y0 + 174, f"one program each, {I('k')} ≤ 6", 22, BLUE))
A(text(NOTE_X, ym - 4, "interpretations disagree", 22, MUTED, anchor="start"))
A(text(NOTE_X, ym + 24, "before the first failure", 22, MUTED, anchor="start"))
A('  </g>')

A('</svg>')
with open(OUT, "w") as f:
    f.write("\n".join(out) + "\n")
print("wrote", OUT)
