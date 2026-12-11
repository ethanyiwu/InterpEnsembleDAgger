def program(robot):
    def objs():
        return [o for o in robot.objects()
                if abs(o.pos[0]) < 1.5 and abs(o.pos[1]) < 1.5 and -0.5 < o.pos[2] < 2.0]

    def find(pred):
        return next(o for o in objs() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()
    is_task = lambda o: is_plate(o) or is_mug(o) or is_pudding(o)

    def on_plate(o, p, tol):
        return (abs(o.pos[0] - p.pos[0]) < p.size[0] / 2 + tol
                and abs(o.pos[1] - p.pos[1]) < p.size[1] / 2 + tol
                and o.pos[2] > p.pos[2])

    def mug_ok():
        m, p = find(is_mug), find(is_plate)
        tol = max(0.04, (max(m.size[0], m.size[1]) - min(p.size[0], p.size[1])) / 2 + 0.04)
        return on_plate(m, p, tol)

    def pud_ok():
        q, p = find(is_pudding), find(is_plate)
        dy = p.pos[1] - q.pos[1]
        return (p.size[1] / 2 < dy < p.size[1] / 2 + 0.1
                and abs(q.pos[0] - p.pos[0]) < 0.06 and not on_plate(q, p, 0.0))

    def pud_target(extra=0.0):
        p, q = find(is_plate), find(is_pudding)
        return (p.pos[0], p.pos[1] - p.size[1] / 2 - min(q.size[0], q.size[1]) / 2 - 0.035 - extra)

    used, moved, state = [], set(), {"stale": False}

    def free_spot(w):
        keep = [tuple(o.pos[:2]) for o in objs() if is_task(o)] + [pud_target()]
        others = [tuple(o.pos[:2]) for o in objs()
                  if not is_task(o) and o.description != w.description] + used
        cands = [(x / 100, y / 100) for x in range(-25, 30, 5) for y in range(-30, 35, 5)]
        s = max(cands, key=lambda s: min([math.dist(s, k) for k in keep]
                                         + [math.dist(s, q) + 0.1 for q in others]))
        used.append(s)
        return s

    def clear_near(pts, rad):
        pz = find(is_plate).pos[2]
        near = lambda o: min(math.dist(o.pos[:2], t) for t in pts)
        others = sorted([o for o in objs() if not is_task(o) and abs(o.pos[2] - pz) < 0.3
                         and o.description not in moved and near(o) < rad], key=near)
        for w in others:
            moved.add(w.description)
            try:
                robot.grasp(w)
                robot.place_at(*free_spot(w))
            except PrimitiveError:
                pass

    def attempt(pred, ok, places, target):
        for i in range(6):
            if ok():
                return
            t = find(pred)
            before = tuple(t.pos)
            clear_near([tuple(t.pos[:2]), target()], 0.2 if i == 0 else 0.3)
            try:
                robot.grasp(find(pred))
                places[i % len(places)]()
            except PrimitiveError:
                continue
            if ok():
                return
            if math.dist(find(pred).pos, before) < 1e-4:
                state["stale"] = True
                return

    def mug_on():
        robot.place_on(find(is_plate))

    def mug_at():
        p = find(is_plate)
        robot.place_at(p.pos[0], p.pos[1])

    def pud_a():
        robot.place_at(*pud_target())

    def pud_b():
        robot.place_at(*pud_target(0.02))

    plate_xy = lambda: tuple(find(is_plate).pos[:2])

    for _ in range(2):
        attempt(is_mug, mug_ok, [mug_on, mug_at], plate_xy)
        attempt(is_pudding, pud_ok, [pud_a, pud_b], pud_target)
        if state["stale"] or (mug_ok() and pud_ok()):
            break
