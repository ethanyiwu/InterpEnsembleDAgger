def program(robot):
    def d2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def d3(a, b):
        return d2(a, b) + (a[2] - b[2]) ** 2

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def scene():
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        return tray, [o for o in objs if o.category == "bowl"]

    def stacked(a, b):
        rad = max(b.size[0], b.size[1]) / 2
        return d2(a.pos, b.pos) < rad ** 2 and a.pos[2] > b.pos[2] + 0.005

    def pick(o):
        p = o.pos
        ok = False
        for _ in range(3):
            try:
                robot.grasp(o)
            except PrimitiveError:
                _, bs = scene()
                o = min(bs, key=lambda b: d2(b.pos, p))
                continue
            ok = True
            g = robot.gripper_pos()
            _, bs = scene()
            if not bs:
                return True
            c = min(bs, key=lambda b: d3(b.pos, g))
            if c.pos[2] > p[2] + 0.02 and d2(c.pos, g) < 0.06 ** 2:
                return True
            if not any(d3(b.pos, p) < 0.01 ** 2 for b in bs):
                return True
            return True
        return ok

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
    R, L = bs[0], bs[-1]

    if stacked(R, L) or stacked(L, R):
        top, bot = (R, L) if stacked(R, L) else (L, R)
        if in_tray(bot, tray):
            return
        if not pick(top):
            return
        dy = -0.15 if tray.pos[1] > bot.pos[1] else 0.15
        robot.place_at(bot.pos[0], bot.pos[1] + dy)
        tray, bs = scene()
        bs = sorted(bs, key=lambda o: o.pos[1])
        R, L = bs[0], bs[-1]

    lp = L.pos
    for i in range(5):
        tray, bs = scene()
        if any(in_tray(o, tray) for o in bs):
            break
        L = min(bs, key=lambda o: d2(o.pos, lp))
        if not pick(L):
            return
        put_in_tray(i)
    tray, bs = scene()
    if not any(in_tray(o, tray) for o in bs):
        return

    for _ in range(3):
        tray, bs = scene()
        inside = [o for o in bs if in_tray(o, tray)]
        if not inside:
            return
        L = min(inside, key=lambda o: d2(o.pos, tray.pos))
        rest = [o for o in bs if o is not L and not stacked(o, L)]
        if not rest:
            return
        R = min(rest, key=lambda o: d2(o.pos, L.pos))
        if not pick(R):
            return
        tray, bs = scene()
        L = min(bs, key=lambda o: d2(o.pos, L.pos) + (0 if in_tray(o, tray) else 1))
        robot.place_on(L)
