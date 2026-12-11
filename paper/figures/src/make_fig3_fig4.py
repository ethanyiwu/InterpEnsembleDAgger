"""Fig. 3 and Fig. 4 of the paper, from the result files (run from the repository root):

  python paper/figures/src/make_fig3_fig4.py

Fig. 3: failures vs expert queries per 100 deployment scenes, one panel per setting, GPT-6.1
programs (Table III), with 95% CIs from the task-level bootstrap in dagger_stats.py. Fig. 4: Naive DAgger on LIBERO-Object "breakfast items" (user A): test
accuracy of the deployed program after each repair, replayed from results/gpt/libero_object/repairs.

Method colours are the dataviz reference categorical palette in fixed order (validated: all
checks pass; aqua and yellow need visible labels on white, so every series is also told apart
by marker shape and the legend).
"""
import glob
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "paper", "figures")
sys.path.insert(0, os.path.join(ROOT, "icd"))

INK, MUTED, GRID = "#1F2328", "#57606A", "#D8DEE4"
METHODS = [  # name, colour, marker
    ("InterpEnsembleDAgger (ours)", "#2a78d6", "o"),
    ("Naive DAgger", "#eb6834", "s"),
    ("EnsembleDAgger", "#1baf7a", "D"),
    ("AskFirst", "#eda100", "^"),
]
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 8, "axes.edgecolor": GRID,
                     "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
                     "axes.titlesize": 8.5, "axes.titlecolor": INK})


KEY = {"InterpEnsembleDAgger (ours)": "ens_interp", "Naive DAgger": "naive", "EnsembleDAgger": "ensemble",
       "AskFirst": "ask_first"}


def fig3():
    import dagger_stats
    YMAX, XMAX = 4.3, 3.2
    res = dagger_stats.analyse("gpt")["settings"]
    fig, axes = plt.subplots(2, 4, figsize=(7.0, 3.6), sharex=True, sharey=True)
    for ax, (title, s) in zip(axes.flat, res.items()):
        ax.set_title(title, loc="left", pad=3)
        ax.grid(True, color=GRID, linewidth=0.5)
        ax.set_axisbelow(True)
        for name, col, mk in METHODS[::-1]:                # ours drawn last, on top
            m = s[KEY[name]]
            f, q = m["F"], m["Q"]
            if f > YMAX:                                    # off-scale: pin to the top, print value and CI
                ax.scatter(q, YMAX - 0.12, s=42, marker=mk, color=col, edgecolor="white", linewidth=1.0,
                           clip_on=False, zorder=3)
                ax.annotate(f"{f:.1f} [{m['F_ci'][0]:.1f}, {m['F_ci'][1]:.1f}]", (q, YMAX - 0.12), xytext=(7, -3),
                            textcoords="offset points", color=INK, fontsize=6.5, zorder=4,
                            bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none"))
            else:                                           # 95% CIs from the task-level bootstrap
                ax.errorbar(q, f, yerr=[[f - m["F_ci"][0]], [m["F_ci"][1] - f]],
                            xerr=[[q - m["Q_ci"][0]], [m["Q_ci"][1] - q]],
                            fmt="none", ecolor=col, elinewidth=0.9, capsize=1.8, alpha=0.85, zorder=2)
                ax.scatter(q, f, s=42, marker=mk, color=col, edgecolor="white", linewidth=1.0, zorder=3)
        ax.set_xlim(-0.15, XMAX)
        ax.set_ylim(-0.15, YMAX)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
    leg = axes.flat[-1]
    leg.axis("off")
    for name, col, mk in METHODS:
        leg.scatter([], [], s=42, marker=mk, color=col, edgecolor="white", label=name)
    leg.legend(loc="center", frameon=False, fontsize=7.5, labelcolor=INK, handletextpad=0.4)
    for ax in axes[1]:
        ax.set_xlabel("Expert queries / 100 scenes")
    for ax in axes[:, 0]:
        ax.set_ylabel("Failures / 100 scenes")
    fig.tight_layout(pad=0.4, w_pad=0.6, h_pad=0.8)
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(OUT, f"fig3_failures_vs_queries.{ext}"), dpi=300)
    print("wrote fig3")


def fig4():
    import replay
    sc = [json.loads(l) for l in open(os.path.join(ROOT, "data", "gpt", "libero_object", "scenes.jsonl"))]
    test = [s for s in sc if s["task"] == 6 and s["split"] == "test"]
    val = [s for s in sc if s["task"] == 6 and s["split"] == "val"]

    def acc(path, scenes):
        f = replay.load_program(path)
        return float(np.mean([replay.replay_one(f, s)[3] for s in scenes]))

    p0 = os.path.join(ROOT, "data", "gpt", "libero_object", "programs", "t6", "P.py")
    fig, ax = plt.subplots(figsize=(3.4, 2.1))
    styles = [("-", 2.4), ("--", 1.4), (":", 1.4)]          # order 3 overlaps order 1: drawn on top, thinner
    for o, (ls, lw) in zip(range(3), styles):
        files = sorted(glob.glob(os.path.join(ROOT, "results", "gpt", "libero_object", "repairs", f"t6_none_o{o}_*.py")))
        cur_val, cur_test = acc(p0, val), acc(p0, test)
        ys = [cur_test]
        for f in files:                                   # Naive DAgger keeps a repair if val acc is no worse
            try:
                v = acc(f, val)
            except Exception:  # noqa: BLE001
                ys.append(cur_test)
                continue
            if v >= cur_val:
                cur_val, cur_test = v, acc(f, test)
            ys.append(cur_test)
        ax.plot(range(len(ys)), 100 * np.array(ys), ls, color="#eb6834" if o != 2 else "#9c3d12", linewidth=lw,
                label=f"stream order {o + 1} ({len(files)} repairs)")
    ax.axhline(100, color=MUTED, linewidth=0.8, linestyle=(0, (4, 3)))
    ax.text(0.5, 96, "correct program", color=MUTED, fontsize=7, va="top")
    ax.set_xlabel("Repairs so far (one per failure)")
    ax.set_ylabel("Test scenes correct (%)")
    ax.set_ylim(-4, 104)
    ax.grid(True, color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.text(24, 15, "orders 1 and 3 stay at 11 of 105 scenes", color=INK, fontsize=6.5)
    ax.legend(frameon=False, fontsize=6.5, labelcolor=INK, loc="center left", bbox_to_anchor=(0.56, 0.6))
    fig.tight_layout(pad=0.4)
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(OUT, f"fig4_naive_breakfast.{ext}"), dpi=300)
    print("wrote fig4")


if __name__ == "__main__":
    fig3()
    fig4()
