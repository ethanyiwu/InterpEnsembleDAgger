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

    def at(bs, p):
        near = [o for o in bs if d2(o.pos, p) < 0.03 ** 2]
        if near:
            return min(near, key=lambda o: o.pos[2])
        return min(bs, key=lambda o: d2(o.pos, p))

    tray, bs = scene()
    if not bs:
        return
    bs = sorted(bs, key=lambda o: o.pos[1])
    if len(bs) < 2:
        if grasp(bs[0]):
            robot.place_on(tray)
        return
    L, R = bs[-1], bs[0]
    lp, rp = L.pos, R.pos

    # 1) put the left bowl in the tray
    for _ in range(3):
        tray, bs = scene()
        L = at(bs, lp)
        if in_tray(L, tray):
            lp = L.pos
            break
        if grasp(L):
            robot.place_on(tray)
        tray, bs = scene()
        inside = [o for o in bs if in_tray(o, tray)]
        if inside:
            lp = min(inside, key=lambda o: (o.pos[2], d2(o.pos, tray.pos))).pos

    # 2) stack the right bowl on the left bowl
    for _ in range(3):
        tray, bs = scene()
        L = at(bs, lp)
        lp = L.pos
        rad = max(L.size[0], L.size[1]) / 2
        if any(o is not L and d2(o.pos, L.pos) < rad ** 2 and o.pos[2] > L.pos[2] + 0.01
               for o in bs):
            break
        others = [o for o in bs if d2(o.pos, L.pos) >= rad ** 2]
        if not others:
            break
        R = min(others, key=lambda o: d2(o.pos, rp))
        if grasp(R):
            robot.place_on(L)
