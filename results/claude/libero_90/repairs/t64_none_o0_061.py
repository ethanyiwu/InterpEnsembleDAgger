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

    def bottom_near(bs, p):
        close = [o for o in bs if d2(o.pos, p) < 0.06 ** 2]
        if close:
            return min(close, key=lambda o: o.pos[2])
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

    def any_in(tray, bs):
        return any(in_tray(o, tray) for o in bs)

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
    R, L = bs[0], bs[-1]
    rp, lp = R.pos, L.pos

    # Wrong-order stack: take left bowl off the right bowl first
    if stacked(L, R) and not in_tray(R, tray):
        if not pick(L):
            return
        dy = -0.15 if tray.pos[1] > R.pos[1] else 0.15
        robot.place_at(R.pos[0], R.pos[1] + dy)
        tray, bs = scene()
        R = min(bs, key=lambda o: d2(o.pos, rp))
        L = max([o for o in bs if o is not R], key=lambda o: o.pos[1])
        rp, lp = R.pos, L.pos

    # Stack right bowl on left bowl (away from the tray)
    if not any_in(tray, bs):
        for _ in range(3):
            tray, bs = scene()
            pr = pair(bs)
            if pr:
                lp = pr[1].pos
                break
            R = min(bs, key=lambda o: d2(o.pos, rp))
            if not pick(R):
                return
            tray, bs = scene()
            L = min(bs, key=lambda o: d2(o.pos, lp))
            robot.place_on(L)

    # Move the stack (via the bottom bowl) into the tray
    for i in range(4):
        tray, bs = scene()
        if any_in(tray, bs):
            break
        L = bottom_near(bs, lp)
        if not pick(L):
            return
        put_in_tray(i)

    tray, bs = scene()
    if not any_in(tray, bs):
        return

    # Ensure the other bowl ends up on the one in the tray
    for _ in range(3):
        tray, bs = scene()
        inside = [o for o in bs if in_tray(o, tray)]
        if not inside:
            return
        L = min(inside, key=lambda o: (o.pos[2], d2(o.pos, tray.pos)))
        rest = [o for o in bs if o is not L and not stacked(o, L)]
        if not rest:
            return
        R = min(rest, key=lambda o: d2(o.pos, L.pos))
        if not pick(R):
            return
        tray, bs = scene()
        L = min(bs, key=lambda o: d2(o.pos, L.pos) + (0 if in_tray(o, tray) else 1))
        robot.place_on(L)
