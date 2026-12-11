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

    def pud_target():
        p, q = find(is_plate), find(is_pudding)
        return (p.pos[0], p.pos[1] - p.size[1] / 2 - min(q.size[0], q.size[1]) / 2 - 0.035)

    used, cleared = [], set()

    def free_spot(w):
        keep = [tuple(o.pos[:2]) for o in objs() if is_task(o)] + [pud_target()]
        others = [tuple(o.pos[:2]) for o in objs()
                  if not is_task(o) and o.description != w.description] + used
        cands = [(x / 100, y / 100) for x in range(-25, 30, 5) for y in range(-30, 35, 5)]
        ok = []
        for r in (0.3, 0.25, 0.2, 0.15):
            ok = [s for s in cands if all(math.dist(s, k) > r for k in keep)
                  and all(math.dist(s, q) > 0.12 for q in others)]
            if ok:
                break
        if not ok:
            s = max(cands, key=lambda s: min(math.dist(s, k) for k in keep))
        else:
            s = min(ok, key=lambda s: math.dist(s, w.pos[:2]))
        used.append(s)
        return s

    def clear_near(pts, rad=0.3):
        pz = find(is_plate).pos[2]
        others = sorted([o for o in objs() if not is_task(o) and abs(o.pos[2] - pz) < 0.3
                         and o.description not in cleared
                         and min(math.dist(o.pos[:2], t) for t in pts) < rad],
                        key=lambda o: min(math.dist(o.pos[:2], t) for t in pts))
        for w in others:
            cleared.add(w.description)
            try:
                robot.grasp(w)
                robot.place_at(*free_spot(w))
            except PrimitiveError:
                pass

    def attempt(pred, ok, place, target):
        for i in range(4):
            if ok():
                return
            t = find(pred)
            if i == 0:
                clear_near([tuple(t.pos[:2]), target()], 0.2)
            before = tuple(find(pred).pos)
            try:
                robot.grasp(find(pred))
                place()
            except PrimitiveError:
                clear_near([tuple(find(pred).pos[:2]), target()])
                continue
            if math.dist(tuple(find(pred).pos), before) < 0.02:
                clear_near([tuple(find(pred).pos[:2]), target()])

    def place_mug():
        p = find(is_plate)
        try:
            robot.place_on(p)
        except PrimitiveError:
            robot.place_at(p.pos[0], p.pos[1])

    def place_pud():
        robot.place_at(*pud_target())

    plate_xy = lambda: tuple(find(is_plate).pos[:2])

    for _ in range(2):
        attempt(is_mug, mug_ok, place_mug, plate_xy)
        attempt(is_pudding, pud_ok, place_pud, pud_target)
        if mug_ok() and pud_ok():
            break
