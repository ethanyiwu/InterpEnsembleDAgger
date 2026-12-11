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

    tray, bowls = scene()
    bowls = sorted(bowls, key=lambda o: o.pos[1])
    if len(bowls) < 2:
        if bowls and grasp(bowls[0]):
            robot.place_on(tray)
        return
    r, l = bowls[0], bowls[-1]
    r0 = r.pos
    lpos = l.pos
    init = sorted(b.pos for b in bowls)
    acted = False

    # left bowl into the tray, then right bowl on top of it
    if grasp(l):
        robot.place_on(tray)
        lpos = tray.pos
        acted = True
        if grasp(r):
            robot.place_on(l)

    def ident():
        tray, bs = scene()
        if len(bs) < 2:
            return tray, None, None
        a, b = bs[0], bs[1]
        if stacked(a, b):
            return tray, b, a
        if stacked(b, a):
            return tray, a, b
        bs = sorted(bs, key=lambda o: d2(o.pos, lpos))
        return tray, bs[0], bs[1]

    # closed-loop repair, tracking which bowl is the left one
    for _ in range(8):
        tray, bs = scene()
        if len(bs) < 2 or (acted and sorted(b.pos for b in bs) == init):
            return
        tray, l, r = ident()
        if stacked(r, l) and in_tray(l, tray):
            return
        if stacked(r, l):
            # never carry the bottom bowl with one inside; unstack first
            if grasp(r):
                robot.place_at(r0[0], r0[1])
                acted = True
        elif not in_tray(l, tray):
            if grasp(l):
                robot.place_on(tray)
                lpos = tray.pos
                acted = True
        else:
            if grasp(r):
                robot.place_on(l)
                acted = True
