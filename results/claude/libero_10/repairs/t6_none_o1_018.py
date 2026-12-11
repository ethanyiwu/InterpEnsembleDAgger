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
        # mug may sink into the plate's recess; only require it not below the plate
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

    def pud_targets():
        p, d, m = find(is_plate), find(is_pud), find(is_mug)
        r = max(d.size[0], d.size[1]) / 2
        edge = min(lo(p, 1), lo(m, 1)) if mug_xy() else lo(p, 1)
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
                robot.grasp(find(pred))
                place(i)
            except PrimitiveError:
                continue
        return ok()

    def pud_place(i):
        ts = pud_targets()
        robot.place_at(*ts[i % len(ts)])

    mug_place = lambda i: robot.place_on(find(is_plate))

    attempt(is_mug, mug_place, mug_ok)
    attempt(is_pud, pud_place, pud_ok)
    for _ in range(2):
        if mug_ok() and pud_ok():
            break
        attempt(is_mug, mug_place, mug_ok, 2)
        attempt(is_pud, pud_place, pud_ok, 2)
