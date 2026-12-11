def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()
    lo = lambda o, k: o.pos[k] - o.size[k] / 2

    def mug_xy():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03
                and abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.03)

    def mug_ok():
        p, m = find(is_plate), find(is_mug)
        return mug_xy() and lo(m, 2) > lo(p, 2) - 0.01

    def pud_ok():
        p, d = find(is_plate), find(is_pud)
        return (d.pos[1] < p.pos[1] - p.size[1] / 2
                and p.pos[1] - d.pos[1] < p.size[1] / 2 + 0.17
                and abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.05)

    def free(x, y, r):
        for o in robot.objects():
            if is_pud(o) or is_plate(o) or (is_mug(o) and mug_ok()):
                continue
            if (abs(o.pos[0] - x) < o.size[0] / 2 + r + 0.02
                    and abs(o.pos[1] - y) < o.size[1] / 2 + r + 0.02):
                return False
        return True

    def clear(x, y, hx, hy, skip):
        return all(skip(o) or abs(o.pos[0] - x) >= o.size[0] / 2 + hx + 0.02
                   or abs(o.pos[1] - y) >= o.size[1] / 2 + hy + 0.02
                   for o in robot.objects())

    def move_plate():
        p, d = find(is_plate), find(is_pud)
        hx, hy = p.size[0] / 2, p.size[1] / 2
        r = max(d.size[0], d.size[1]) / 2
        cs = [(i * 0.02, j * 0.02) for i in range(-5, 6) for j in range(-6, 7)]
        cs = [c for c in cs if clear(c[0], c[1], hx, hy, is_plate)
              and clear(c[0], c[1] - hy - r - 0.03, r, r,
                        lambda o: is_plate(o) or is_pud(o))]
        if not cs:
            return
        x, y = min(cs, key=lambda c: math.hypot(c[0], c[1]))
        if math.hypot(x, y) > math.hypot(p.pos[0], p.pos[1]) - 0.03:
            return
        try:
            robot.grasp(p)
            robot.place_at(x, y)
        except PrimitiveError:
            pass

    def pud_targets():
        p, d = find(is_plate), find(is_pud)
        r = max(d.size[0], d.size[1]) / 2
        edge = min(lo(p, 1), lo(find(is_mug), 1)) if mug_xy() else lo(p, 1)
        ts = [(p.pos[0] + dx, edge - r - gap)
              for gap in (0.03, 0.05, 0.02, 0.07) for dx in (0.0, -0.03, 0.03, -0.06)]
        ts = [t for t in ts if p.pos[1] - t[1] < p.size[1] / 2 + 0.16]
        good = [t for t in ts if free(t[0], t[1], r)]
        return good or ts

    def attempt(pred, place, ok, n=4):
        for i in range(n):
            if ok():
                return True
            try:
                o = find(pred)
                z0 = o.pos[2]
                robot.grasp(o)
                lifted = find(pred).pos[2] > z0 + 0.01
                place(i if lifted else i + 1)
            except PrimitiveError:
                continue
        return ok()

    def pud_place(i):
        ts = pud_targets()
        robot.place_at(*ts[i % len(ts)])

    def mug_place(i):
        p = find(is_plate)
        if i % 2 == 0:
            robot.place_on(p)
        else:
            robot.place_at(p.pos[0], p.pos[1])

    if not attempt(is_mug, mug_place, mug_ok):
        move_plate()
        attempt(is_mug, mug_place, mug_ok)
    attempt(is_pud, pud_place, pud_ok)
    for _ in range(3):
        if mug_ok() and pud_ok():
            break
        attempt(is_mug, mug_place, mug_ok, 2)
        attempt(is_pud, pud_place, pud_ok, 2)
