def program(robot):
    def d2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def in_tray(o, t):
        dx = abs(o.pos[0] - t.pos[0])
        dy = abs(o.pos[1] - t.pos[1])
        if dx < t.size[0] / 2 + o.size[0] / 2 * 0.6 and dy < t.size[1] / 2 + o.size[1] / 2 * 0.6:
            return True
        table_z = t.pos[2] - t.size[2] / 2
        raised = o.pos[2] - o.size[2] / 2 > table_z + 0.004
        return raised and dx < (t.size[0] + o.size[0]) / 2 and dy < (t.size[1] + o.size[1]) / 2

    def scene():
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        return tray, [o for o in objs if o.category == "bowl"]

    def stacked(a, b):
        rad = max(b.size[0], b.size[1]) / 2
        return d2(a.pos, b.pos) < rad ** 2 and a.pos[2] > b.pos[2] + 0.003

    def pair(bs):
        for a in bs:
            for b in bs:
                if a is not b and stacked(a, b):
                    return a, b
        return None

    def near(p, only=None):
        tray, bs = scene()
        if only is not None:
            bs = [o for o in bs if only(o, tray)] or bs
        return min(bs, key=lambda o: d2(o.pos, p))

    def pick(o):
        p = o.pos
        for _ in range(3):
            try:
                robot.grasp(o)
                return True
            except PrimitiveError:
                _, bs = scene()
                if not bs:
                    return False
                o = min(bs, key=lambda b: d2(b.pos, p))
        return False

    def put_in_tray(i):
        t, _ = scene()
        if i % 2 == 0:
            robot.place_on(t)
        else:
            robot.place_at(t.pos[0], t.pos[1])

    def clear(src, dst):
        ax, ay = src[0], src[1]
        vx, vy = dst[0] - ax, dst[1] - ay
        n2 = vx * vx + vy * vy or 1e-9
        tray, _ = scene()
        for o in robot.objects():
            if o.category in ("bowl", "tray") or in_tray(o, tray):
                continue
            t = max(0.0, min(1.0, ((o.pos[0] - ax) * vx + (o.pos[1] - ay) * vy) / n2))
            ex, ey = o.pos[0] - (ax + t * vx), o.pos[1] - (ay + t * vy)
            d = math.hypot(ex, ey)
            if d > 0.09 + max(o.size[0], o.size[1]) / 2:
                continue
            if d < 1e-6:
                ex, ey, d = -vy, vx, math.sqrt(n2)
            try:
                robot.grasp(o)
            except PrimitiveError:
                continue
            robot.place_at(o.pos[0] + 0.13 * ex / d, o.pos[1] + 0.13 * ey / d)

    tray, bs = scene()
    if not bs:
        return
    if len(bs) < 2:
        for i in range(4):
            tray, bs = scene()
            if in_tray(bs[0], tray) or not pick(bs[0]):
                return
            put_in_tray(i)
        return

    bs = sorted(bs, key=lambda o: o.pos[1])
    rp, lp = bs[0].pos, bs[-1].pos

    pr = pair(bs)
    if pr and in_tray(pr[1], tray):
        return
    if pr:
        a, b = pr
        top_is_left = a.pos[1] > b.pos[1]
        if not pick(a):
            return
        dy = -0.15 if tray.pos[1] > b.pos[1] else 0.15
        moved = (b.pos[0], b.pos[1] + dy)
        robot.place_at(moved[0], moved[1])
        if top_is_left:
            lp, rp = moved, b.pos
        else:
            rp, lp = moved, b.pos

    # Put the left bowl into the tray first
    prev = None
    stuck = 0
    for i in range(4):
        tray, bs = scene()
        L = min(bs, key=lambda o: d2(o.pos, lp))
        if in_tray(L, tray):
            break
        if prev is not None and d2(L.pos, prev) < 1e-4:
            stuck += 1
            if stuck >= 2:
                break
            clear(L.pos, tray.pos)
            L = near(L.pos)
        prev = L.pos
        if not pick(L):
            break
        put_in_tray(i)
        lp = L.pos if d2(near(L.pos).pos, L.pos) < 1e-4 else scene()[0].pos

    tray, bs = scene()
    if not any(in_tray(o, tray) for o in bs):
        # Left bowl won't move into the tray on its own: stack first, then carry the stack
        L = min(bs, key=lambda o: d2(o.pos, lp))
        rest = [o for o in bs if o is not L]
        if not rest:
            return
        R = min(rest, key=lambda o: d2(o.pos, rp))
        if not stacked(R, L):
            if not pick(R):
                return
            robot.place_on(near(L.pos))
        for i in range(4):
            tray, bs = scene()
            bottom = min(bs, key=lambda o: (d2(o.pos, L.pos) > 0.003, o.pos[2]))
            if in_tray(bottom, tray):
                break
            top = [o for o in bs if o is not bottom and stacked(o, bottom)]
            target = bottom if i % 2 == 0 or not top else top[0]
            if not pick(target):
                return
            put_in_tray(i // 2)
            L = near(tray.pos)

    # Then stack the other bowl on the one in the tray
    prev = None
    for _ in range(4):
        tray, bs = scene()
        inside = [o for o in bs if in_tray(o, tray)]
        if not inside:
            return
        L = min(inside, key=lambda o: (o.pos[2], d2(o.pos, tray.pos)))
        rest = [o for o in bs if o is not L and not stacked(o, L)]
        if not rest:
            return
        R = min(rest, key=lambda o: d2(o.pos, L.pos))
        if prev is not None and d2(R.pos, prev) < 1e-4:
            clear(R.pos, L.pos)
            R = near(R.pos)
        prev = R.pos
        if not pick(R):
            return
        tray, bs = scene()
        L = min(bs, key=lambda o: d2(o.pos, L.pos) + (0 if in_tray(o, tray) else 1))
        robot.place_on(L)
