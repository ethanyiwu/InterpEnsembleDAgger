def program(robot):
    def objs():
        return [o for o in robot.objects()
                if abs(o.pos[0]) < 1.5 and abs(o.pos[1]) < 1.5 and -0.5 < o.pos[2] < 2.0]

    def find(pred):
        return min([o for o in objs() if pred(o)], key=lambda o: len(o.description))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()
    is_task = lambda o: is_plate(o) or is_mug(o) or is_pudding(o)

    def on_plate(o, p, tol):
        return (abs(o.pos[0] - p.pos[0]) < p.size[0] / 2 + tol
                and abs(o.pos[1] - p.pos[1]) < p.size[1] / 2 + tol
                and o.pos[2] - o.size[2] / 2 > p.pos[2] - p.size[2] / 2 + 0.004)

    def mug_ok():
        m, p = find(is_mug), find(is_plate)
        return on_plate(m, p, 0.0) and math.dist(m.pos[:2], p.pos[:2]) < max(0.05, min(p.size[0], p.size[1]) / 2)

    def pud_ok():
        q, p = find(is_pudding), find(is_plate)
        dy = q.pos[1] - p.pos[1]
        return (p.size[1] / 2 < dy < p.size[1] / 2 + 0.11
                and abs(q.pos[0] - p.pos[0]) < 0.05 and not on_plate(q, p, 0.0))

    def pud_target():
        p, q, m = find(is_plate), find(is_pudding), find(is_mug)
        half = max(p.size[1] / 2, max(m.size[0], m.size[1]) / 2)
        return (p.pos[0], p.pos[1] + half + max(q.size[0], q.size[1]) / 2 + 0.02)

    used = []
    state = {"stale": False}

    def free_spot(w):
        avoid = [pud_target(), tuple(find(is_plate).pos[:2])]
        keep = [tuple(o.pos[:2]) for o in objs() if o.description != w.description]
        keep += avoid + used
        cands = [(x / 100, y / 100) for x in range(-25, 30, 5) for y in range(-30, 35, 5)]
        far = [c for c in cands if min(math.dist(c, a) for a in avoid) > 0.15]
        s = max(far or cands, key=lambda s: min(math.dist(s, k) for k in keep))
        used.append(s)
        return s

    def put_mug():
        robot.place_on(find(is_plate))

    def put_pud():
        robot.place_at(*pud_target())

    def grab(o):
        robot.grasp(o)
        g = robot.gripper_pos()
        near = [x for x in objs() if math.dist(x.pos, g) < 0.15]
        if near and o.description not in [x.description for x in near]:
            h = min(near, key=lambda x: math.dist(x.pos, g))
            if is_pudding(h):
                put_pud()
            elif is_mug(h) and h.description == find(is_mug).description:
                put_mug()
            else:
                robot.place_at(*free_spot(h))
            return False
        return True

    def clear_near(points, r):
        for w in [o for o in objs() if not is_task(o)
                  and min(math.dist(o.pos[:2], t) for t in points) < r]:
            try:
                if grab(w):
                    robot.place_at(*free_spot(w))
            except PrimitiveError:
                pass

    def attempt(pred, ok, place, target):
        stale = 0
        for i in range(6):
            if ok():
                return True
            if i > 0:
                clear_near([tuple(find(pred).pos[:2]), target()], 0.12 + 0.05 * min(i, 4))
            before = tuple(find(pred).pos)
            try:
                if grab(find(pred)):
                    place()
                else:
                    continue
            except PrimitiveError:
                continue
            if ok():
                return True
            if math.dist(before, find(pred).pos) < 0.002:
                stale += 1
                if stale >= 3:
                    state["stale"] = True
                    return True
            else:
                stale = 0
        return False

    plate_xy = lambda: tuple(find(is_plate).pos[:2])
    mug_done = pud_done = False
    for _ in range(4):
        if not mug_done:
            mug_done = attempt(is_mug, mug_ok, put_mug, plate_xy)
        if not pud_done:
            pud_done = attempt(is_pudding, pud_ok, put_pud, pud_target)
        if mug_done and pud_done:
            if state["stale"]:
                break
            mug_done, pud_done = mug_ok(), pud_ok()
            if mug_done and pud_done:
                break
