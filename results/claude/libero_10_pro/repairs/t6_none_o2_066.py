def program(robot):
    def find(pred):
        return next((o for o in robot.objects() if pred(o)), None)

    is_plate = lambda o: o.category == "plate"
    is_pud = lambda o: "pudding" in o.description.lower()
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    rad = lambda o: math.hypot(o.size[0], o.size[1]) / 2
    moved = {}
    trusted = {}
    stale_n = {}

    def tryp(fn, *a):
        try:
            fn(*a)
            return True
        except PrimitiveError:
            return False

    def drop_here():
        g = robot.gripper_pos()
        tryp(robot.place_at, g[0], g[1])

    def to_plate():
        pl = find(is_plate)
        return pl is not None and (tryp(robot.place_on, pl) or tryp(robot.place_at, pl.pos[0], pl.pos[1]))

    def stale(pred, before, goal):
        o = find(pred)
        if o is None or before is None:
            return False
        d = math.dist(o.pos[:2], before[:2])
        return d < 0.003 or d < math.dist(o.pos[:2], goal[:2])

    def mark_stale(key):
        stale_n[key] = stale_n.get(key, 0) + 1
        if stale_n[key] >= 3:
            trusted[key] = True

    def on_plate(o):
        p = find(is_plate)
        if o is None or p is None:
            return False
        table = p.pos[2] - p.size[2] / 2
        dx, dy = abs(o.pos[0] - p.pos[0]), abs(o.pos[1] - p.pos[1])
        bottom = o.pos[2] - o.size[2] / 2
        inside = dx < p.size[0] / 2 + 0.02 and dy < p.size[1] / 2 + 0.02 and bottom > table - 0.01
        overlap = dx < (p.size[0] + o.size[0]) / 2 and dy < (p.size[1] + o.size[1]) / 2
        return inside or (overlap and bottom > table + 0.005)

    def grab(pred, home=None):
        for i in range(2):
            o = find(pred)
            if o is None or not tryp(robot.grasp, o):
                return False
            n = find(pred)
            if i == 0 and n is not None and math.dist(n.pos, o.pos) < 0.003:
                if home is not None:
                    put_back = home()
                else:
                    pl = find(is_plate)
                    put_back = (on_plate(o) and pl is not None and tryp(robot.place_on, pl)) \
                        or tryp(robot.place_at, o.pos[0], o.pos[1])
                if not put_back:
                    drop_here()
                continue
            return True
        return True

    mug_ok = lambda: trusted.get("mug") or on_plate(find(is_mug))

    def edge():
        pl = find(is_plate)
        e = pl.pos[1] - pl.size[1] / 2
        for o in robot.objects():
            if not (is_pud(o) or is_plate(o)) and on_plate(o):
                e = min(e, o.pos[1] - o.size[1] / 2)
        return e

    def pud_ok():
        if trusted.get("pud"):
            return True
        p, pl = find(is_pud), find(is_plate)
        if p is None:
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
               for gap in (0.04, 0.07, 0.1, 0.03) for dx in (0.0, 0.03, -0.03)]
        out = [t for t in out if spot_free(t[0], t[1], rad(p), p.description)]
        return out or [(pl.pos[0], e - hy - 0.05)]

    def free_spots(o, t, need):
        pl = find(is_plate)
        pts = []
        for i in range(12):
            for j in range(12):
                x, y = -0.22 + 0.04 * i, -0.22 + 0.04 * j
                if (math.hypot(x - pl.pos[0], y - pl.pos[1]) < rad(pl) + rad(o) + 0.03
                        or (abs(x - pl.pos[0]) < 0.12 and pl.pos[1] - 0.25 < y < pl.pos[1])
                        or math.hypot(x - t.pos[0], y - t.pos[1]) < need
                        or not spot_free(x, y, rad(o), o.description)):
                    continue
                pts.append((x, y))
        pts.sort(key=lambda q: math.hypot(q[0] - o.pos[0], q[1] - o.pos[1]))
        return pts[:6]

    def clear_around(t, slack=0.05):
        for o in robot.objects():
            d = o.description
            if d == t.description or is_plate(o) or on_plate(o) or moved.get(d, 0) >= 2:
                continue
            if math.hypot(o.pos[0] - t.pos[0], o.pos[1] - t.pos[1]) >= rad(o) + rad(t) + slack:
                continue
            need = rad(o) + rad(t) + 0.05
            cands = (targets() if is_pud(o) else []) + free_spots(o, t, need)
            moved[d] = moved.get(d, 0) + 1
            home = to_plate if is_mug(o) else None
            if cands and grab(lambda q, d=d: q.description == d, home):
                if is_mug(o) and to_plate():
                    continue
                if not any(tryp(robot.place_at, x, y) for x, y in cands):
                    drop_here()

    m0 = find(is_mug)
    if m0 is not None and not mug_ok():
        clear_around(m0, 0.0)

    corr = [0.0, 0.0]
    for k in range(20):
        if not mug_ok():
            m0 = find(is_mug)
            before = m0.pos if m0 is not None else None
            if grab(is_mug, to_plate):
                pl = find(is_plate)
                cx, cy = pl.pos[0], pl.pos[1]
                aim = (cx + corr[0], cy + corr[1])
                if corr == [0.0, 0.0] or k % 2 == 0:
                    done = tryp(robot.place_on, pl)
                    aim = (cx, cy) if done else aim
                else:
                    done = False
                done = (done or tryp(robot.place_at, *aim)
                        or tryp(robot.place_on, pl) or tryp(robot.place_at, cx, cy))
                if not done:
                    drop_here()
                m = find(is_mug)
                if done and stale(is_mug, before, (cx, cy)):
                    mark_stale("mug")
                elif done and m is not None and not mug_ok():
                    clip = lambda v: max(-0.06, min(0.06, v))
                    corr = [clip(aim[0] - m.pos[0]), clip(aim[1] - m.pos[1])]
            else:
                m = find(is_mug)
                if m is not None:
                    clear_around(m)
        if (mug_ok() or k >= 4) and not pud_ok():
            p0 = find(is_pud)
            before = p0.pos if p0 is not None else None
            if grab(is_pud):
                placed = next(((x, y) for x, y in targets() if tryp(robot.place_at, x, y)), None)
                if placed is not None:
                    if stale(is_pud, before, placed):
                        mark_stale("pud")
                else:
                    drop_here()
            else:
                p = find(is_pud)
                if p is not None:
                    clear_around(p)
        if mug_ok() and pud_ok():
            break
