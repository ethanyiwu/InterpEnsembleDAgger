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
    l0 = bowls[-1].pos
    lpos = l0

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

    def carry(l, tray):
        nonlocal lpos, tries
        old = l.pos
        to_tray(l, tray, tries)
        tries += 1
        tray, bs = scene()
        inside = [o for o in bs if in_tray(o, tray)]
        if inside:
            lpos = min(inside, key=lambda o: d2(o.pos, tray.pos)).pos
        else:
            lpos = min(bs, key=lambda o: d2(o.pos, old)).pos
        return d2(lpos, old) > 0.01 ** 2

    fails = 0
    tries = 0
    stuck = 0
    instack = 0
    tstack = 0
    stack_first = False
    for _ in range(20):
        tray, l, r = ident()
        if l is None or fails >= 3 or tries >= 10:
            return
        if stacked(r, l) and in_tray(l, tray):
            return
        if stacked(r, l):
            if stack_first:
                ok = grasp(l)
                if ok:
                    carry(l, tray)
            else:
                ok = grasp(r)
                if ok:
                    robot.place_at(r0[0], r0[1])
        elif not in_tray(l, tray):
            if stack_first:
                ok = grasp(r)
                if ok:
                    robot.place_on(l)
                    tstack += 1
                    if tstack >= 4:
                        return
            else:
                ok = grasp(l)
                if ok:
                    if not carry(l, tray):
                        stuck += 1
                        if stuck >= 2:
                            stack_first = True
        else:
            if stack_first:
                ok = grasp(l)
                if ok:
                    robot.place_at(l0[0], l0[1])
                    lpos = l0
            else:
                ok = grasp(r)
                if ok:
                    robot.place_on(l)
                    instack += 1
                    if instack >= 2:
                        stack_first = True
        fails = 0 if ok else fails + 1
