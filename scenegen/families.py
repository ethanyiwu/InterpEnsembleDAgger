"""Test-scene families: relocation (control), duplicate, near_tie.

All scenes are built from a template layout (an original LIBERO scene of the
same task), so object types, sizes, heights, fixtures and the gripper position
are real. Only xy positions change, plus one extra bowl in ``duplicate``.
"""
import copy

import numpy as np

from . import checker

FAMILIES = ("relocation", "duplicate", "near_tie")
FAMILY_CODE = {"original": 0, "relocation": 1, "duplicate": 2, "near_tie": 3}
CLEARANCE = 0.01          # min xy gap between object footprints (m)
NEAR_TIE_MAX = 0.06       # near_tie: checker margin in [MARGIN, NEAR_TIE_MAX] ...
NEAR_TIE_MIN_RULES = None  # ... or (if set) at least this many simple rules pick the other bowl.
                          # Off by default: in random layouts >=2 rules disagree ~75% of the time,
                          # which would make near_tie indistinguishable from relocation.


def scene_seed(task, family, idx):
    return task * 100_000 + FAMILY_CODE[family] * 10_000 + idx


# ------------------------------------------------------------------ geometry

def workspace(templates, pad=0.06):
    """xy box covering every object position in the templates, plus ``pad``."""
    pts = np.array([o["pos"][:2] for t in templates for o in t["objects"]])
    lo, hi = pts.min(0) - pad, pts.max(0) + pad
    return lo, hi


def _footprint(o, pos=None):
    p = np.asarray((pos if pos is not None else o["pos"])[:2])
    h = np.asarray(o["size"][:2]) / 2
    return p - h, p + h


def _overlaps(a, b, gap=CLEARANCE):
    (alo, ahi), (blo, bhi) = a, b
    return bool(np.all(alo - gap < bhi) and np.all(blo - gap < ahi))


def place_free(obj, placed, box, rng, tries=200):
    """Sample an xy for ``obj`` inside ``box`` that overlaps nothing in ``placed``."""
    lo, hi = box
    half = np.asarray(obj["size"][:2]) / 2
    for _ in range(tries):
        p = rng.uniform(lo + half, hi - half)
        fp = _footprint(obj, p)
        if not any(_overlaps(fp, _footprint(q)) for q in placed):
            return p
    return None


def relayout(template, fixtures, box, rng):
    """All objects get new random non-overlapping positions; None on failure."""
    objs = copy.deepcopy(template["objects"])
    placed = list(fixtures)
    for o in rng.permutation(len(objs)):
        p = place_free(objs[o], placed, box, rng)
        if p is None:
            return None
        objs[o]["pos"] = [round(float(p[0]), 3), round(float(p[1]), 3), objs[o]["pos"][2]]
        placed.append(objs[o])
    return objs


# ------------------------------------------------------------------ families

def _base(template, task, family, idx):
    s = {k: copy.deepcopy(v) for k, v in template.items()
         if k in ("suite", "fixtures", "gripper")}
    s.setdefault("suite", "libero_spatial")
    return {"scene_id": f"t{task}_{family}_{idx:03d}", "suite": s["suite"], "task": task,
            "family": family, "split": "test", "seed": scene_seed(task, family, idx),
            "instruction": checker.TASKS[task][0], "objects": None,
            "fixtures": s.get("fixtures", []), "gripper": s.get("gripper"),
            "correct": None, "source": "scenegen:pose_override"}


def _finish(scene, task, table_center, kind_ok):
    """Label the scene; return it only if it is unambiguous and passes ``kind_ok``."""
    corr = checker.correct_actions(scene, task, table_center=table_center)
    if corr is None:
        return None
    m = checker.margin(scene, task, table_center)
    dis = checker.rules_disagreeing(scene, task, table_center)
    if not kind_ok(m, dis):
        return None
    scene["correct"] = corr
    scene["meta"] = {"margin": round(m, 4) if np.isfinite(m) else None, "rules_disagree": dis}
    return scene


def make_relocation(template, task, idx, box, table_center, rng):
    s = _base(template, task, "relocation", idx)
    s["objects"] = relayout(template, s["fixtures"], box, rng)
    return s["objects"] and _finish(s, task, table_center, lambda m, d: True)


def make_near_tie(template, task, idx, box, table_center, rng,
                  max_margin=None, min_rules=None):
    max_margin = NEAR_TIE_MAX if max_margin is None else max_margin
    min_rules = NEAR_TIE_MIN_RULES if min_rules is None else min_rules
    s = _base(template, task, "near_tie", idx)
    s["objects"] = relayout(template, s["fixtures"], box, rng)
    ok = lambda m, d: m <= max_margin or (min_rules is not None and len(d) >= min_rules)  # noqa: E731
    return s["objects"] and _finish(s, task, table_center, ok)


def make_duplicate(template, task, idx, box, table_center, rng):
    """Template layout (unchanged) + a third black bowl that does not satisfy the phrase."""
    s = _base(template, task, "duplicate", idx)
    if checker.correct_actions(template, task, table_center=table_center) is None:
        # Template is ambiguous for this phrase (happens with --builtin): start
        # from a re-sampled layout instead, and record that in the scene.
        objs = relayout(template, s["fixtures"], box, rng)
        if objs is None:
            return None
        template = dict(template, objects=objs)
        s["base_relocated"] = True
    objs = copy.deepcopy(template["objects"])
    bowls = checker.by_category({"objects": objs}, checker.BOWL)
    extra = copy.deepcopy(bowls[0])
    n = 1
    ids = {o["id"] for o in objs}
    while f"akita_black_bowl_{n}" in ids:
        n += 1
    extra["id"] = f"akita_black_bowl_{n}"
    p = place_free(extra, list(s["fixtures"]) + objs, box, rng)
    if p is None:
        return None
    extra["pos"] = [round(float(p[0]), 3), round(float(p[1]), 3), extra["pos"][2]]
    s["objects"] = objs + [extra]
    # The original right bowl must stay right; the new bowl must not satisfy the phrase.
    before = checker.correct_actions(template, task, table_center=table_center)
    out = _finish(s, task, table_center, lambda m, d: True)
    if out is None or before is None or out["correct"] != before:
        return None
    return out


MAKERS = {"relocation": make_relocation, "duplicate": make_duplicate, "near_tie": make_near_tie}


def generate(templates, task, family, n, box, table_center=None, master_seed=0, max_tries=5000):
    """``n`` labelled scenes of one family for one task.

    Each scene draws its own template (round robin over the task's original
    scenes) and its own RNG, so scene ``idx`` is reproducible on its own.
    """
    out, idx, tries = [], 0, 0
    while len(out) < n and tries < max_tries:
        rng = np.random.default_rng([master_seed, task, FAMILY_CODE[family], idx, tries])
        tmpl = templates[(idx + tries) % len(templates)]
        s = MAKERS[family](tmpl, task, idx, box, table_center, rng)
        tries += 1
        if s:
            s["template"] = tmpl.get("scene_id")
            out.append(s)
            idx += 1
    if len(out) < n:
        import sys
        print(f"WARNING: task {task} {family}: only {len(out)}/{n} scenes after {max_tries} tries "
              "(workspace too crowded or phrase too strict; try --box or --pad)", file=sys.stderr)
    return out
