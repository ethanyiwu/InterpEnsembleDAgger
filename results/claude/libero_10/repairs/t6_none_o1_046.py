def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()
    key = lambda o: is_plate(o) or is_mug(o) or is_pud(o)
    lo = lambda o, k: o.pos[k] - o.size[k] / 2
    rad = lambda o: max(o.size[0], o.size[1]) / 2
    clip = lambda v: max(-0.15, min(0.15, v))
    dist = lambda a, b: math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])
    S = {'blind': False}
    moved = set()

    def mug_ok():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03
                and abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.03
                and lo(m, 2) > lo(p, 2) - 0.01)

    def pud_ok():
        p, d = find(is_plate), find(is_pud)
        return (d.pos[1] < lo(p, 1)
                and p.pos[1] - d.pos[1] < p.size[1] / 2 + 0.17
                and abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.05)

    def clear(x, y, hx, hy, skip, m=0.02):
        return all(skip(o) or abs(o.pos[0] - x) >= o.size[0] / 2 + hx + m
                   or abs(o.pos[1] - y) >= o.size[1] / 2 + hy + m
                   for o in robot.objects())

    def pud_targets(only_free=False, gs=(0.03, 0.05, 0.02, 0.07)):
        p, d, m = find(is_plate), find(is_pud), find(is_mug)
        r = rad(d)
        edge = min(lo(p, 1), lo(m, 1)) if mug_ok() else lo(p, 1)
        ts = [(p.pos[0] + dx, edge - r - g) for g in gs
              for dx in (0.0, -0.03, 0.03, -0.06)]
        ts = [t for t in ts if p.pos[1] - t[1] < p.size[1] / 2 + 0.14]
        skip = lambda o: is_pud(o) or is_plate(o) or (is_mug(o) and mug_ok())
        good = [t for t in ts if clear(t[0], t[1], r, r, skip)]
        return good if only_free else (good or ts)

    def declutter(b):
        moved.add(b.description)
        p = find(is_plate)
        tg = [find(is_mug), find(is_pud)]
        hx, hy = b.size[0] / 2, b.size[1] / 2
        cs = [(i * 0.03, j * 0.03) for i in range(-7, 7) for j in range(-9, 10)]
        cs = [c for c in cs
              if all(math.hypot(c[0] - u.pos[0], c[1] - u.pos[1]) > 0.27 for u in tg)
              and not (abs(c[0] - p.pos[0]) < p.size[0] / 2 + hx + 0.08
                       and lo(p, 1) - 0.25 < c[1] < p.pos[1] + p.size[1] / 2 + hy + 0.03)
              and clear(c[0], c[1], hx, hy, lambda o: o.description == b.description, 0.03)]
        if not cs:
            return
        x, y = min(cs, key=lambda c: math.hypot(c[0] - b.pos[0], c[1] - b.pos[1]))
        try:
            robot.grasp(b)
            robot.place_at(x, y)
        except PrimitiveError:
            pass

    def blockers(x, y, r):
        return [b for b in robot.objects() if not key(b)
                and b.description not in moved
                and math.hypot(b.pos[0] - x, b.pos[1] - y) < r]

    def move_plate():
        p, d = find(is_plate), find(is_pud)
        hx, hy, r = p.size[0] / 2, p.size[1] / 2, rad(d)
        cs = [(i * 0.02, j * 0.02) for i in range(-5, 6) for j in range(-6, 7)]
        cs = [c for c in cs if clear(c[0], c[1], hx, hy, is_plate, 0.05)
              and clear(c[0], c[1] - hy - r - 0.03, r, r,
                        lambda o: is_plate(o) or is_pud(o), 0.05)]
        if not cs:
            return
        x, y = min(cs, key=lambda c: math.hypot(c[0], c[1]))
        if math.hypot(x, y) > math.hypot(p.pos[0], p.pos[1]) - 0.03:
            return
        x0, y0, z0 = p.pos
        try:
            robot.grasp(p)
            robot.place_at(x, y)
            if find(is_plate).pos[2] > z0 + 0.02:
                robot.place_at(x0, y0)
        except PrimitiveError:
            pass

    def unchanged(a, b):
        return (math.hypot(a[0] - b[0], a[1] - b[1]) < 0.005
                and abs(a[2] - b[2]) < 0.005)

    def attempt(pred, ok, goal, n=4):
        off, same = [0.0, 0.0], 0
        for i in range(n):
            if ok():
                return True
            o = find(pred)
            x0 = tuple(o.pos)
            p = find(is_plate)
            on = goal is None and i % 2 == 0
            tx, ty = (p.pos[0], p.pos[1]) if goal is None else goal(i)
            cx, cy = (tx, ty) if on else (tx - off[0], ty - off[1])
            try:
                robot.grasp(o)
                if on:
                    robot.place_on(p)
                else:
                    robot.place_at(cx, cy)
            except PrimitiveError:
                continue
            o = find(pred)
            if unchanged(tuple(o.pos), x0):
                same += 1
                if same >= 3:
                    S['blind'] = True
                    return False
                bs = [b for b in robot.objects() if not key(b)
                      and b.description not in moved and dist(b, o) < 0.35]
                if bs:
                    declutter(min(bs, key=lambda b: dist(b, o)))
                continue
            same = 0
            if goal is None and i >= 1 and not ok():
                bs = blockers(tx, ty, 0.25)
                if bs:
                    declutter(min(bs, key=lambda b: math.hypot(b.pos[0] - tx, b.pos[1] - ty)))
                    off = [0.0, 0.0]
                    continue
            if abs(o.pos[0] - tx) < 0.2 and abs(o.pos[1] - ty) < 0.2:
                off = [clip(o.pos[0] - cx), clip(o.pos[1] - cy)]
        return ok()

    def pud_goal(i):
        ts = pud_targets()
        return ts[i % len(ts)]

    def pud_goal_far(i):
        ts = pud_targets(gs=(0.07, 0.05, 0.09))
        return ts[i % len(ts)]

    def blind_pud():
        try:
            robot.grasp(find(is_pud))
            robot.place_at(*pud_targets()[0])
        except PrimitiveError:
            pass

    def blind_mug():
        for k in range(2):
            if mug_ok():
                return
            try:
                p = find(is_plate)
                robot.grasp(find(is_mug))
                if k == 0:
                    robot.place_on(p)
                else:
                    robot.place_at(p.pos[0], p.pos[1])
            except PrimitiveError:
                pass

    def run():
        d, m, p = find(is_pud), find(is_mug), find(is_plate)
        on_plate = (abs(d.pos[0] - p.pos[0]) < p.size[0] / 2
                    and abs(d.pos[1] - p.pos[1]) < p.size[1] / 2)
        if not pud_ok() and not mug_ok() and (dist(d, m) < 0.15 or on_plate):
            attempt(is_pud, pud_ok, pud_goal_far, 3)
            if S['blind']:
                blind_mug()
                blind_pud()
                return
        for _ in range(3):
            if S['blind'] or (mug_ok() and pud_ok()):
                break
            attempt(is_mug, mug_ok, None, 6)
            if S['blind']:
                blind_mug()
                if not pud_ok():
                    blind_pud()
                break
            if mug_ok():
                attempt(is_pud, pud_ok, pud_goal)

    p = find(is_plate)
    if (not mug_ok() and math.hypot(p.pos[0], p.pos[1]) > 0.13
            and not pud_targets(True)):
        move_plate()

    run()

    if not mug_ok():
        p = find(is_plate)
        if math.hypot(p.pos[0], p.pos[1]) > 0.1:
            S['blind'] = False
            move_plate()
            run()

    for _ in range(2):
        if mug_ok() and pud_ok():
            break
        p = find(is_plate)
        for b in sorted(blockers(p.pos[0], p.pos[1], 0.3), key=lambda b: dist(b, p)):
            declutter(b)
        S['blind'] = False
        run()
