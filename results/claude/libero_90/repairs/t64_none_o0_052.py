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
        if not in_tray(bs[0], tray) and grasp(bs[0]):
            robot.place_on(tray)
        return
    bs = sorted(bs, key=lambda o: o.pos[1])
    L, R = bs[-1], bs[0]
    rp = R.pos

    # 1) put the left bowl into the tray (once)
    if not in_tray(L, tray):
        if not grasp(L):
            return
        robot.place_on(tray)

    # 2) re-identify: right bowl hasn't moved; left bowl is the one closest to the tray
    tray, bs = scene()
    R = min(bs, key=lambda o: d3(o.pos, rp))
    others = [o for o in bs if o is not R]
    if not others:
        return
    L = min(others, key=lambda o: d2(o.pos, tray.pos))
    rad = max(L.size[0], L.size[1]) / 2
    if d2(R.pos, L.pos) < rad ** 2 and R.pos[2] > L.pos[2]:
        return
    if grasp(R):
        robot.place_on(L)
