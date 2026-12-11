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

    tray, bs = scene()
    bs = sorted(bs, key=lambda o: o.pos[1])
    if not bs:
        return
    if len(bs) < 2:
        if grasp(bs[0]):
            robot.place_on(tray)
        return
    L, R = bs[-1], bs[0]
    lp, rp = L.pos, R.pos

    def find(p):
        tray, bs = scene()
        return tray, min(bs, key=lambda o: d2(o.pos, p))

    # 1) put the left bowl in the tray
    for _ in range(3):
        tray, L = find(lp)
        if in_tray(L, tray):
            break
        if grasp(L):
            robot.place_on(tray)
            tray, L = find((tray.pos[0], tray.pos[1]))
        lp = L.pos

    # 2) stack the right bowl on the left bowl (now in the tray)
    for _ in range(3):
        tray, bs = scene()
        others = [o for o in bs if d2(o.pos, lp) > 1e-6]
        if not others:
            break
        R = min(others, key=lambda o: d2(o.pos, rp))
        rad = max(L.size[0], L.size[1]) / 2
        if d2(R.pos, L.pos) < rad ** 2 and in_tray(R, tray):
            break
        if grasp(R):
            robot.place_on(L)
        tray, L = find(lp)
        lp = L.pos
