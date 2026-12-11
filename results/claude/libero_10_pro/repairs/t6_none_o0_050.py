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
    trusted = set()

    def on_plate(o, p, tol):
        return (abs(o.pos[0] - p.pos[0]) < p.size[0] / 2 + tol
                and abs(o.pos[1] - p.pos[1]) < p.size[1] / 2 + tol
                and o.pos[2] > p.pos[2])

    def mug_ok():
        if "mug" in trusted:
            return True
        m, p = find(is_mug), find(is_plate)
        tol = max(0.04, (max(m.size[0], m.size[1]) - min(p.size[0], p.size[1])) / 2 + 0.04)
        return on_plate(m, p, tol)

    def pud_ok():
        if "pud" in trusted:
            return True
        q, p = find(is_pudding), find(is_plate)
        dy = p.pos[1] - q.pos[1]
        return (p.size[1] / 2 < dy < p.size[1] / 2 + 0.12
                and abs(q.pos[0] - p.pos[0]) < 0.06 and not on_plate(q, p, 0.0))

    def pud_target(extra=0.0):
        p, q, m = find(is_plate), find(is_pudding), find(is_mug)
        half = max(p.size[1] / 2, max(m.size[0], m.size[1]) / 2)
        return (p.pos[0], p.pos[1] - half - max(q.size[0], q.size[1]) / 2 - 0.035 - extra)

    used, moved = [], set()

    def free_spot(w):
        keep = [tuple(o.pos[:2]) for o in objs() if is_task(o) and o.description != w.description] + [pud_target()]
        others = [tuple(o.pos[:2]) for o in objs()
                  if not is_task(o) and o.description != w.description] + used
        cands = [(x / 100, y / 100) for x in range(-25, 30, 5) for y in range(-30, 35, 5)]
        s = max(cands, key=lambda s: min([math.dist(s, k) for k in keep]
                                         + [math.dist(s, q) + 0.1 for q in others]))
        used.append(s)
        return s

    def grab(o):
        pre = {x.description: tuple(x.pos[:2]) for x in objs()}
        robot.grasp(o)
        g = robot.gripper_pos()
        near = [x for x in objs() if math.dist(x.pos, g) < 0.15]
        if near and o.description not in [x.description for x in near]:
            h = min(near, key=lambda x: math.dist(x.pos, g))
            if is_pudding(h):
                robot.place_at(*pud_target())
            elif is_mug(h):
                trusted.discard("pud")
                robot.place_on(find(is_plate))
            elif is_task(h) and h.description in pre:
                robot.place_at(*pre[h.description])
            else:
                robot.place_at(*free_spot(h))
            return False
        return True

    def clear_near(zones):
        pz = find(is_plate).pos[2]
        near = lambda o: min(math.dist(o.pos[:2], t) - r for t, r in zones)
        others = sorted([o for o in objs() if not is_task(o) and abs(o.pos[2] - pz) < 0.3
                         and o.description not in moved and near(o) < 0], key=near)
        for w in others:
            try:
                if not grab(w):
                    continue
                robot.place_at(*free_spot(w))
                moved.add(w.description)
            except PrimitiveError:
                pass

    def attempt(name, pred, ok, places, target):
        n = 0
        for i in range(6):
            if ok():
                return
            t = find(pred)
            clear_near([(tuple(t.pos[:2]), 0.12 if i == 0 else 0.2),
                        (target(), 0.2 if i == 0 else 0.3)])
            if ok():
                return
            before = tuple(find(pred).pos)
            try:
                if not grab(find(pred)):
                    continue
                places[n % len(places)]()
                n += 1
            except PrimitiveError:
                continue
            if tuple(find(pred).pos) == before:
                trusted.add(name)
                return

    def mug_on():
        trusted.discard("pud")
        robot.place_on(find(is_plate))

    def mug_at():
        trusted.discard("pud")
        p = find(is_plate)
        robot.place_at(p.pos[0], p.pos[1])

    def pud_a():
        robot.place_at(*pud_target())

    def pud_b():
        robot.place_at(*pud_target(0.02))

    plate_xy = lambda: tuple(find(is_plate).pos[:2])

    for k in range(4):
        attempt("mug", is_mug, mug_ok, [mug_on, mug_at], plate_xy)
        if mug_ok() or k == 3:
            attempt("pud", is_pudding, pud_ok, [pud_a, pud_b], pud_target)
        if mug_ok() and pud_ok():
            break
