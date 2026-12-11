"""Geometric ground truth for the LIBERO-Spatial bowl tasks.

Each task's instruction picks one black bowl with a spatial phrase. The checker
scores every bowl against that phrase (lower cost = better match) and returns the
best bowl only when it wins by at least ``MARGIN`` metres. Scenes without a clear
winner are ambiguous and get discarded by the generator.

The checker is only used to label scenes. No trigger or program ever sees it.
"""
from dataclasses import dataclass

import numpy as np

MARGIN = 0.03          # the right bowl must win by at least 3 cm
BOWL = "bowl"
PLACE_TARGET = "plate"

# World xy of the table centre, used by task 2 ("from table center").
# Override with --table-center, or fit it with ``fit_table_center`` on val scenes.
TABLE_CENTER = (0.0, 0.0)


@dataclass(frozen=True)
class Phrase:
    kind: str            # "next_to", "between" or "center"
    refs: tuple = ()     # categories of the reference objects


TASKS = {
    0: ("pick up the black bowl between the plate and the ramekin and place it on the plate",
        Phrase("between", ("plate", "ramekin"))),
    1: ("pick up the black bowl next to the ramekin and place it on the plate",
        Phrase("next_to", ("ramekin",))),
    2: ("pick up the black bowl from table center and place it on the plate",
        Phrase("center")),
    6: ("pick up the black bowl next to the cookie box and place it on the plate",
        Phrase("next_to", ("cookie_box",))),
    8: ("pick up the black bowl next to the plate and place it on the plate",
        Phrase("next_to", ("plate",))),
}


def xy(o):
    return np.asarray(o["pos"][:2], dtype=float)


def by_category(scene, cat):
    return [o for o in scene["objects"] if o["category"] == cat]


def _seg_dist(p, a, b):
    ab = b - a
    t = np.clip(np.dot(p - a, ab) / max(np.dot(ab, ab), 1e-12), 0.0, 1.0)
    return float(np.linalg.norm(p - (a + t * ab)))


def bowl_cost(scene, bowl, phrase, table_center=None):
    """How badly ``bowl`` fits the phrase (metres; lower is better)."""
    p = xy(bowl)
    if phrase.kind == "center":
        c = np.asarray(table_center if table_center is not None else TABLE_CENTER, dtype=float)
        return float(np.linalg.norm(p - c))
    refs = [by_category(scene, c) for c in phrase.refs]
    if any(len(r) != 1 for r in refs):
        raise ValueError(f"{scene.get('scene_id')}: expected exactly one of each {phrase.refs}")
    if phrase.kind == "next_to":
        return float(np.linalg.norm(p - xy(refs[0][0])))
    if phrase.kind == "between":
        return _seg_dist(p, xy(refs[0][0]), xy(refs[1][0]))
    raise ValueError(phrase.kind)


def rank_bowls(scene, task, table_center=None):
    """[(cost, bowl), ...] sorted best first."""
    phrase = TASKS[task][1]
    costs = [(bowl_cost(scene, b, phrase, table_center), b) for b in by_category(scene, BOWL)]
    return sorted(costs, key=lambda cb: cb[0])


def margin(scene, task, table_center=None):
    r = rank_bowls(scene, task, table_center)
    return r[1][0] - r[0][0] if len(r) > 1 else float("inf")


def correct_actions(scene, task, min_margin=MARGIN, table_center=None):
    """The right [[action, id], ...], or None if the scene is ambiguous."""
    r = rank_bowls(scene, task, table_center)
    if not r or (len(r) > 1 and r[1][0] - r[0][0] < min_margin):
        return None
    plates = by_category(scene, PLACE_TARGET)
    if len(plates) != 1:
        return None
    return [["grasp", r[0][1]["id"]], ["place_on", plates[0]["id"]]]


# --------------------------------------------------------------- simple rules
# Plausible-but-wrong selection rules. A scene where some of them pick a
# different bowl than the checker is one where a program with a slightly wrong
# rule would fail; the near_tie family is built from such scenes.

def simple_rules(task):
    rules = {
        "nearest_gripper": lambda s, b: float(np.linalg.norm(xy(b) - np.asarray(s["gripper"][:2]))),
        "leftmost": lambda s, b: -xy(b)[1],          # largest y = leftmost from the robot
        "frontmost": lambda s, b: xy(b)[0],          # smallest x = closest to the robot base
    }
    phrase = TASKS[task][1]
    refs = set(phrase.refs) | {PLACE_TARGET}
    for c in sorted(refs):
        rules[f"nearest_{c}"] = (lambda c: lambda s, b: float(np.linalg.norm(xy(b) - xy(by_category(s, c)[0]))))(c)
    return rules


def rules_disagreeing(scene, task, table_center=None):
    """Names of simple rules whose pick differs from the checker's best bowl."""
    best = rank_bowls(scene, task, table_center)[0][1]["id"]
    bowls = by_category(scene, BOWL)
    out = []
    for name, f in simple_rules(task).items():
        pick = min(bowls, key=lambda b: f(scene, b))["id"]
        if pick != best:
            out.append(name)
    return out


# --------------------------------------------------------------- calibration

def agreement_on_val(scenes, table_center=None, min_margin=0.0):
    """Check the checker against LIBERO's own labels on original scenes.

    Returns {task: (n_agree, n_total, [scene_ids that disagree])}. On original
    scenes the ``correct`` field comes from the BDDL goal, so the checker should
    agree with it on (nearly) every scene; if not, the phrase definition is wrong.
    """
    out = {}
    for s in scenes:
        if s.get("family") != "original" or s["task"] not in TASKS:
            continue
        got = correct_actions(s, s["task"], min_margin, table_center)
        ok = got is not None and got[0][1] == s["correct"][0][1]
        a, n, bad = out.get(s["task"], (0, 0, []))
        out[s["task"]] = (a + ok, n + 1, bad + ([] if ok else [s["scene_id"]]))
    return out


def fit_table_center(scenes, task=2):
    """Estimate the table centre as the mean position of the correct bowl in
    original task-2 scenes (LIBERO places it in a table-centre region)."""
    pts = []
    for s in scenes:
        if s.get("task") == task and s.get("family") == "original":
            target = s["correct"][0][1]
            pts += [xy(o) for o in s["objects"] if o["id"] == target]
    return tuple(np.mean(pts, axis=0).round(3)) if pts else None
