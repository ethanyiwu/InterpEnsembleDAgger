def program(robot):
    def find(pred):
        return next((o for o in robot.objects() if pred(o)), None)

    is_plate = lambda o: o.category == "plate"
    is_pud = lambda o: "pudding" in o.description.lower()
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    rad = lambda o: math.hypot(o.size[0], o.size[1]) / 2
    trusted, stale_n = {}, {}

    def tryp(fn, *a):
        try:
            fn(*a)
            return True
        except PrimitiveError:
            return False

    def on_plate(o):
        p = find(is_plate)
        if o is None or p is None:
            return False
        table = p.pos[2] - p.size[2] / 2
        dx, dy = abs(o.pos[0] - p.pos[0]), abs(o.pos[1] - p.pos[1])
        bottom = o.pos[2] - o.size[2] / 2
        return dx < p.size[0] / 2 + 0.02 and dy < p.size[1] / 2 + 0.02 and bottom > table - 0.01

    def edge():
        pl = find(is_plate)
        e = pl.pos[1] - pl.size[1] / 2
        for o in robot.objects():
            if not (is_pud(o) or is_plate(o)) and on_plate(o):
                e = min(e, o.pos[1] - o.size[1] / 2)
        return e

    def mug_ok():
        return trusted.get("mug") or on_plate(find(is_mug))

    def pud_ok():
        if trusted.get("pud"):
            return True
        p, pl = find(is_pud), find(is_plate)
        if p is None or pl is None:
            return False
        e = edge()
        return (p.pos[1] + p.size[1] / 2 < e + 0.01 and p.pos[1] > e - 0.22
                and abs(p.pos[0] - pl.pos[0]) < pl.size[0] / 2 + 0.05
                and p.pos[2] < pl.pos[2] + 0.04)

    def spot_free(x, y, r, me):
        if abs(x) > 0.25 or abs(y) > 0.25:
            return False
        return all(o.description == me or is_plate(o) or on_plate(o)
                   or math.hypot(o.pos[0] - x, o.pos[1] - y) >= rad(o) + r + 0.01
                   for o in robot.objects())

    def targets():
        pl, p = find(is_plate), find(is_pud)
        e, hy = edge(), p.size[1] / 2
        out = [(pl.pos[0] + dx, e - hy - gap)
               for gap in (0.04, 0.07, 0.03, 0.1) for dx in (0.0, 0.03, -0.03)]
        out = [t for t in out if spot_free(t[0], t[1], rad(p), p.description)]
        return out or [(pl.pos[0], e - hy - 0.05)]

    def grab(pred):
        for _ in range(3):
            o = find(pred)
            if o is None:
                return False
            if not tryp(robot.grasp, o):
                continue
            n = find(pred)
            if n is not None and math.dist(n.pos, o.pos) >= 0.003:
                return True
            g = robot.gripper_pos()
            if n is not None and math.dist(n.pos, g) < 0.08:
                return True
            return True
        return False

    def note(key, pred, before, goal):
        o = find(pred)
        if o is None or before is None:
            return
        d = math.dist(o.pos[:2], before[:2])
        if d < 0.003 or d < math.dist(o.pos[:2], goal[:2]):
            stale_n[key] = stale_n.get(key, 0) + 1
            if stale_n[key] >= 3:
                trusted[key] = True

    for k in range(20):
        if not mug_ok():
            m0 = find(is_mug)
            before = m0.pos if m0 is not None else None
            if grab(is_mug):
                pl = find(is_plate)
                done = (tryp(robot.place_on, pl) or tryp(robot.place_at, pl.pos[0], pl.pos[1]))
                if not done:
                    g = robot.gripper_pos()
                    tryp(robot.place_at, g[0], g[1])
                else:
                    note("mug", is_mug, before, pl.pos)
        if (mug_ok() or k >= 4) and not pud_ok():
            p0 = find(is_pud)
            before = p0.pos if p0 is not None else None
            if grab(is_pud):
                placed = next(((x, y) for x, y in targets() if tryp(robot.place_at, x, y)), None)
                if placed is not None:
                    note("pud", is_pud, before, placed)
                else:
                    g = robot.gripper_pos()
                    tryp(robot.place_at, g[0], g[1])
        if mug_ok() and pud_ok():
            break
