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

    def stacked(a, b):
        rad = max(b.size[0], b.size[1]) / 2
        return d2(a.pos, b.pos) < rad ** 2 and a.pos[2] > b.pos[2] + 0.005

    tray, bs = scene()
    if not bs:
        return
    if len(bs) < 2:
        if not in_tray(bs[0], tray) and grasp(bs[0]):
            robot.place_on(tray)
        return

    bs = sorted(bs, key=lambda o: o.pos[1])
    R, L = bs[0], bs[-1]

    # already stacked: done if in tray, otherwise unstack first
    if stacked(R, L) or stacked(L, R):
        top, bot = (R, L) if stacked(R, L) else (L, R)
        if in_tray(bot, tray):
            return
        if not grasp(top):
            return
        dy = -0.15 if tray.pos[1] > bot.pos[1] else 0.15
        robot.place_at(bot.pos[0], bot.pos[1] + dy)
        tray, bs = scene()
        bs = sorted(bs, key=lambda o: o.pos[1])
        R, L = bs[0], bs[-1]

    # 1) put the left bowl into the tray
    for _ in range(2):
        if in_tray(L, tray):
            break
        if not grasp(L):
            return
        robot.place_on(tray)
        tray, bs = scene()
        inside = [o for o in bs if in_tray(o, tray)]
        if inside:
            L = min(inside, key=lambda o: d2(o.pos, tray.pos))
    if not in_tray(L, tray):
        return

    # 2) stack the right bowl (the one outside the tray) on the left bowl
    tray, bs = scene()
    L = min([o for o in bs if in_tray(o, tray)], key=lambda o: d2(o.pos, tray.pos))
    rest = [o for o in bs if o is not L]
    if not rest:
        return
    R = min(rest, key=lambda o: d2(o.pos, L.pos) if not in_tray(o, tray) else 1e9)
    if stacked(R, L):
        return
    if grasp(R):
        robot.place_on(L)
