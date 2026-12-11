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

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def scene():
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        return tray, [o for o in objs if o.category == "bowl"]

    def stacked(top, bot):
        rad = max(bot.size[0], bot.size[1]) / 2
        return d2(top.pos, bot.pos) < rad ** 2 and top.pos[2] > bot.pos[2] + 0.003

    tray, bowls = scene()
    bowls = sorted(bowls, key=lambda o: o.pos[1])
    if len(bowls) < 2:
        if bowls and grasp(bowls[0]):
            robot.place_on(tray)
        return
    st = [bowls[0].pos, bowls[-1].pos]  # right, left

    def find():
        tray, bs = scene()
        best = None
        for a in bs:
            for b in bs:
                if a is not b:
                    c = d2(a.pos, st[0]) + d2(b.pos, st[1])
                    if best is None or c < best[0]:
                        best = (c, a, b)
        r, l = best[1], best[2]
        if stacked(l, r) and not stacked(r, l):
            r, l = l, r
        st[0], st[1] = r.pos, l.pos
        return tray, r, l

    n = [0]

    def to_tray(tray):
        if n[0] % 2 == 0:
            robot.place_on(tray)
        else:
            robot.place_at(tray.pos[0], tray.pos[1])
        n[0] += 1

    fails = 0
    for k in range(14):
        tray, r, l = find()
        if stacked(r, l):
            if in_tray(l, tray):
                return
            # carry the stack into the tray
            if not grasp(l):
                return
            to_tray(tray)
            continue
        lt = in_tray(l, tray)
        if not lt and fails >= 2:
            # stacking in place keeps failing: put the left bowl in the tray first
            if not grasp(l):
                return
            to_tray(tray)
            fails = 0
            continue
        if not grasp(r):
            if lt or not grasp(l):
                return
            to_tray(tray)
            continue
        if lt or fails % 2 == 0:
            # never place_at onto a bowl sitting in the tray: it knocks it out
            robot.place_on(l)
        else:
            robot.place_at(l.pos[0], l.pos[1])
        tray, r, l = find()
        if not stacked(r, l):
            fails += 1
