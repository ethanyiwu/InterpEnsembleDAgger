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

    def d3(a, b):
        return d2(a, b) + (a[2] - b[2]) ** 2

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def scene():
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        return tray, [o for o in objs if o.category == "bowl"]

    tray, bs = scene()
    if not bs:
        return
    if len(bs) < 2:
        if grasp(bs[0]):
            robot.place_on(tray)
        return
    bs = sorted(bs, key=lambda o: o.pos[1])
    lp, rp = bs[-1].pos, bs[0].pos

    def ident():
        # re-identify left/right bowls by best joint match to expected positions
        tray, bs = scene()
        best = None
        for a in bs:
            for b in bs:
                if a is b:
                    continue
                c = d3(a.pos, lp) + d3(b.pos, rp)
                if best is None or c < best[0]:
                    best = (c, a, b)
        return tray, best[1], best[2]

    # 1) put the left bowl into the tray
    for _ in range(3):
        tray, L, R = ident()
        if in_tray(L, tray):
            break
        if grasp(L):
            robot.place_on(tray)
            lp = (tray.pos[0], tray.pos[1], tray.pos[2])
            tray, L, R = ident()
            lp = L.pos

    # 2) stack the right bowl on the left bowl (in the tray)
    for _ in range(3):
        tray, L, R = ident()
        lp = L.pos
        rad = max(L.size[0], L.size[1]) / 2
        if d2(R.pos, L.pos) < rad ** 2 and R.pos[2] >= L.pos[2] and in_tray(L, tray):
            break
        if grasp(R):
            robot.place_on(L)
            rp = (L.pos[0], L.pos[1], L.pos[2] + 0.05)
