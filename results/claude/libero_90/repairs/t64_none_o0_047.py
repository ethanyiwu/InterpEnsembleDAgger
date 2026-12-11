def program(robot):
    def grasp(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return True
            except PrimitiveError:
                pass
        return False

    def d2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def scene():
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        return tray, [o for o in objs if o.category == "bowl"]

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def stacked(top, bot):
        rad = max(bot.size[0], bot.size[1]) / 2
        return d2(top.pos, bot.pos) < rad ** 2 and top.pos[2] > bot.pos[2] + 0.003

    def to_tray(tray, k):
        if k % 2 == 0:
            robot.place_on(tray)
        else:
            robot.place_at(tray.pos[0], tray.pos[1])

    tray, bs = scene()
    bs = sorted(bs, key=lambda o: o.pos[1])
    if len(bs) < 2:
        if bs and grasp(bs[0]):
            robot.place_on(tray)
        return
    lp, rp = bs[-1].pos, bs[0].pos
    l0 = lp

    def ident():
        tray, bs = scene()
        if len(bs) < 2:
            return tray, None, None
        bs = sorted(bs, key=lambda o: min(d2(o.pos, lp), d2(o.pos, rp)))[:2]
        a, b = bs
        if stacked(a, b):
            return tray, b, a
        if stacked(b, a):
            return tray, a, b
        c = [(d2(a.pos, lp), a, b), (d2(b.pos, lp), b, a),
             (d2(a.pos, rp), b, a), (d2(b.pos, rp), a, b)]
        t = min(c, key=lambda t: t[0])
        return tray, t[1], t[2]

    mode = 0
    tt = 0
    ss = 0
    fails = 0
    for _ in range(16):
        tray, L, R = ident()
        if L is None or fails >= 3:
            return
        lp, rp = L.pos, R.pos
        st = stacked(R, L)
        lin = in_tray(L, tray)
        if st and lin:
            return
        if st:
            ok = grasp(L)
            if ok:
                to_tray(tray, tt)
                tt += 1
        elif not lin:
            if mode == 1:
                ok = grasp(R)
                if ok:
                    robot.place_on(L)
            else:
                ok = grasp(L)
                if ok:
                    to_tray(tray, tt)
                    tt += 1
                    if tt >= 3:
                        mode = 1
        else:
            if mode == 1:
                ok = grasp(L)
                if ok:
                    robot.place_at(l0[0], l0[1])
            else:
                ok = grasp(R)
                if ok:
                    robot.place_on(L)
                    ss += 1
                    if ss >= 2:
                        mode = 1
        fails = 0 if ok else fails + 1
