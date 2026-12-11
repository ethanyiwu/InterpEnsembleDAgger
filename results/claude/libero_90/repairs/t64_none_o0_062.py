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

    # If bowls are already stacked outside the tray, take the top one off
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
    for i in range(4):
        tray, bs = scene()
        L = min(bs, key=lambda o: d2(o.pos, lp))
        if in_tray(L, tray):
            break
        if not pick(L):
            return
        put_in_tray(i)
        tray, _ = scene()
        lp = tray.pos

    # Then stack the other bowl on the one in the tray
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
