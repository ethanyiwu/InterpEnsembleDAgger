"""Scene rows: read them out of the simulator, and rebuild them in it.

- ``scene_row``: the current simulator state as a ``scenes.jsonl`` row.
- ``bddl_goal_actions``: the ``correct`` actions from a BDDL ``(On X Y)`` goal.
- ``realize``: build a LIBERO env that shows exactly a given scene row, for rollouts.
"""
import re

import numpy as np

import perturb
import sim
from api import CATALOG, FIXTURES, RobotAPI, _type_of
from primitives import Robot

SETTLE_STEPS = 10


def _r(v):
    return [round(float(x), 3) for x in v]


def _entry(robot, name, table):
    cat, desc = table[_type_of(name)][:2]
    lo, hi = robot.aabb(name)
    return {"id": name, "category": cat, "description": desc,
            "pos": _r((lo + hi) / 2), "size": _r(hi - lo)}


def scene_row(robot, **fields):
    """The current scene as a row. Objects are listed in the simulator's order, which is
    the order ``RobotAPI.objects()`` shuffles; ``fields`` fill in scene_id, task, etc."""
    objs = [_entry(robot, n, CATALOG) for n in robot.object_names() if _type_of(n) in CATALOG]
    fix = [_entry(robot, n, FIXTURES) for n in robot.fixture_names() if _type_of(n) in FIXTURES]
    row = dict(fields)
    row.update(objects=objs, fixtures=fix, gripper=_r(robot.eef))
    return row


def bddl_goal_actions(bddl_text):
    """'(:goal (And (On akita_black_bowl_1 plate_1)))' -> [["grasp", bowl], ["place_on", plate]]."""
    goal = bddl_text[bddl_text.index("(:goal"):]
    pairs = re.findall(r"\(On\s+(\S+)\s+(\S+?)\)", goal)
    if len(pairs) != 1:
        raise ValueError(f"expected one (On X Y) goal, got {pairs}")
    obj, target = pairs[0]
    return [["grasp", obj], ["place_on", target]]


def table_regions(robot, bddl_text):
    """Table regions declared in the BDDL as [{name, center, half}] (axis-aligned boxes, metres)."""
    out = []
    for name, target in re.findall(r"\(\s*(\w+)\s*\n\s*\(:target\s+(\w+)\)", bddl_text):
        if not target.endswith("table"):
            continue
        site = f"{target}_{name}"
        try:
            sid = robot.sim.model.site_name2id(site)
        except ValueError:
            continue
        c = robot.sim.data.site_xpos[sid]
        h = robot.sim.model.site_size[sid]
        out.append({"name": site, "center": _r(c[:2]), "half": _r(h[:2])})
    return out


def goal_actions(bddl_text, objects, fixtures, regions):
    """Multi-step goal -> [["grasp", X], [place, Y], ...] in goal order.

    (In X basket_1_contain_region) -> place_on basket_1; (On X plate_1) -> place_on plate_1;
    (On X <table region>) -> place_at <region>; (On X flat_stove_1_cook_region) -> place_on stove."""
    goal = bddl_text[bddl_text.index("(:goal"):]
    acts = []
    for obj, tgt in re.findall(r"\((?:On|In)\s+(\S+)\s+(\S+?)\)", goal):
        base = tgt.rsplit("_contain_region", 1)[0]
        if tgt in objects:
            place = ["place_on", tgt]
        elif tgt.endswith("_contain_region") and base in objects:
            place = ["place_on", base]
        elif tgt in {r["name"] for r in regions}:
            place = ["place_at", tgt]
        else:
            fx = [f for f in fixtures if tgt.startswith(f + "_")]
            if not fx:
                raise ValueError(f"cannot map goal target {tgt}")
            place = ["place_on", fx[0]]
        acts += [["grasp", obj], place]
    return acts


# ------------------------------------------------------------------ rebuild

def _extra_objects(scene, bddl_text):
    """Objects in the scene that the task's BDDL does not declare (e.g. a third bowl)."""
    block = bddl_text[bddl_text.index("(:objects"):bddl_text.index("(:obj_of_interest")]
    declared = set(block.split())
    return [o for o in scene["objects"] if o["id"] not in declared]


def _set_xy(robot, name, xy):
    """Move a free-jointed object so its bounding-box centre is at ``xy``, keeping its
    height and orientation. (The body origin is not always the box centre.)"""
    j = robot.inner.objects_dict[name].joints[0]
    q = robot.sim.data.get_joint_qpos(j).copy()
    q[:2] += np.asarray(xy) - robot.pose(name)[:2]
    q[2] += 0.003                       # lift slightly so it never starts inside the table
    robot.sim.data.set_joint_qpos(j, q)
    robot.sim.data.set_joint_qvel(j, np.zeros(6))


def realize(scene, render=False, size=256, tag=None):
    """Build an env that shows ``scene``. Returns (env, robot_factory, max_xy_error_m).

    ``source`` decides how:
      - ``libero_init:<i>``: LIBERO's own initial state i (original scenes).
      - anything else (e.g. ``scenegen:pose_override``): reset the task's BDDL, add one
        object for every id the BDDL does not declare (``perturb.add_object``), then set
        every object's xy to the scene's ``pos`` and let things settle.
    ``robot_factory()`` returns (Robot, RobotAPI) whose ``objects()`` order matches replay.
    """
    suite, task_id = scene["suite"], scene["task"]
    env0, task, inits = sim.make_env(suite, task_id)
    env0.close()
    base = open(perturb.original_bddl(task)).read()
    src = scene.get("source", "")

    if src.startswith("libero_init:"):
        env, _, _ = sim.make_env(suite, task_id, render=render, size=size)
        env.reset()
        env.set_init_state(inits[int(src.split(":")[1])])
    elif src.startswith("libero_pro_swap:"):
        import os
        import safe_init
        pro = os.path.join(sim.ROOT, "third_party", "LIBERO-PRO-hf")
        bddl = os.path.join(pro, "bddl_files", f"{suite}_swap", task.bddl_file)
        pinit = safe_init.load_init_states(os.path.join(pro, "init_files", f"{suite}_swap",
                                                        task.bddl_file.replace(".bddl", ".pruned_init")))
        env, _, _ = sim.make_env(suite, task_id, render=render, bddl_file=bddl, size=size)
        env.reset()
        env.set_init_state(pinit[int(src.split(":")[1])])
    else:
        text = base
        for k, o in enumerate(_extra_objects(scene, base)):
            # spawn in a free corner of the table (table frame == world frame in xy),
            # then move it to its scene position with the other objects below
            x, y = 0.28, 0.05 + 0.12 * k
            text, _ = perturb.add_object(text, _type_of(o["id"]), f"extra_region_{k}",
                                         (x - 0.01, y - 0.01, x + 0.01, y + 0.01), inst_name=o["id"])
        text = perturb.set_language(text, scene["instruction"])
        text = perturb.set_goal(text, scene["correct"])
        bddl = perturb.write(text, tag or scene["scene_id"])
        env, _, _ = sim.make_env(suite, task_id, render=render, bddl_file=bddl, size=size)
        np.random.seed(scene.get("seed", 0))
        env.reset()
        robot = Robot(env)
        for o in scene["objects"]:
            _set_xy(robot, o["id"], o["pos"][:2])
        robot.sim.forward()

    for _ in range(SETTLE_STEPS):
        env.step(np.zeros(7))

    probe = Robot(env)
    err = max(float(np.linalg.norm(probe.pose(o["id"])[:2] - np.asarray(o["pos"][:2])))
              for o in scene["objects"])
    order = [o["id"] for o in scene["objects"]]

    def robot_factory(record=False, max_steps=900):
        r = Robot(env, max_steps=max_steps, record=record)
        return r, RobotAPI(r, seed=scene.get("seed", 0), order=order)

    return env, robot_factory, err
