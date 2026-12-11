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

    def to_tray(o, tray, k):
        # cycle placement strategies in case place_on(tray) has no effect
        tx, ty = tray.pos[0], tray.pos[1]
        q = max(0.0, (tray.size[0] - o.size[0]) / 2) * 0.8
        spots = [None, (tx, ty), (tx - q, ty), (tx + q, ty)]
        s = spots[k % len(spots)]
        if s is None:
            robot.place_on(tray)
        else:
            robot.place_at(s[0], s[1])

    tray, bowls = scene()
    bowls = sorted(bowls, key=lambda o: o.pos[1])
    if len(bowls) < 2:
        if bowls and grasp(bowls[0]):
            robot.place_on(tray)
        return
    r0 = bowls[0].pos
    lpos = bowls[-1].pos

    def ident():
        tray, bs = scene()
        if len(bs) < 2:
            return tray, None, None
        for a in bs:
            for b in bs:
                if a is not b and stacked(a, b):
                    return tray, b, a
        l = min(bs, key=lambda o: d2(o.pos, lpos))
        r = min((o for o in bs if o is not l), key=lambda o: d2(o.pos, r0))
        return tray, l, r

    fails = 0
    tries = 0
    for _ in range(12):
        tray, l, r = ident()
        if l is None or fails >= 3:
            return
        if stacked(r, l) and in_tray(l, tray):
            return
        if stacked(r, l):
            # never carry the bottom bowl with one inside; unstack first
            ok = grasp(r)
            if ok:
                robot.place_at(r0[0], r0[1])
        elif not in_tray(l, tray):
            ok = grasp(l)
            if ok:
                to_tray(l, tray, tries)
                tries += 1
                tray, bs = scene()
                inside = [o for o in bs if in_tray(o, tray)]
                if inside:
                    lpos = min(inside, key=lambda o: d2(o.pos, tray.pos)).pos
                else:
                    lpos = min(bs, key=lambda o: d2(o.pos, l.pos)).pos
                    ok = tries < 8
        else:
            ok = grasp(r)
            if ok:
                robot.place_on(l)
        fails = 0 if ok else fails + 1
