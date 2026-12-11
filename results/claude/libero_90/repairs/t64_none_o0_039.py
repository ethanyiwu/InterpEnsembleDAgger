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
    last = [bowls[0].pos, bowls[-1].pos]  # right, left

    def find():
        tray, bs = scene()
        best = None
        for a in bs:
            for b in bs:
                if a is not b:
                    c = d2(a.pos, last[0]) + d2(b.pos, last[1])
                    if best is None or c < best[0]:
                        best = (c, a, b)
        r, l = best[1], best[2]
        if stacked(l, r) and not stacked(r, l):
            r, l = l, r
        last[0], last[1] = r.pos, l.pos
        return tray, r, l

    def to_tray(tray, k):
        if k % 2 == 0:
            robot.place_on(tray)
        else:
            robot.place_at(tray.pos[0], tray.pos[1])

    # 1) put the left bowl into the tray
    for k in range(4):
        tray, r, l = find()
        if in_tray(l, tray) or stacked(r, l):
            break
        if grasp(l):
            to_tray(tray, k)

    # 2) stack the right bowl on the left bowl
    for k in range(5):
        tray, r, l = find()
        if stacked(r, l):
            break
        if grasp(r):
            robot.place_on(l)

    # 3) make sure the stack ends up in the tray
    for k in range(4):
        tray, r, l = find()
        if not stacked(r, l):
            if grasp(r):
                robot.place_on(l)
            continue
        if in_tray(l, tray):
            return
        if grasp(l):
            to_tray(tray, k)
