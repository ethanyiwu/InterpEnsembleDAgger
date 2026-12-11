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

    def pair(bs):
        # returns (bottom, top) if two bowls are stacked, else None
        for b in bs:
            rad = max(b.size[0], b.size[1]) / 2
            tops = [o for o in bs if o is not b and d2(o.pos, b.pos) < rad ** 2
                    and o.pos[2] > b.pos[2] + 0.01]
            if tops:
                return b, tops[0]
        return None

    tray, bs = scene()
    if not bs:
        return
    if len(bs) < 2:
        if grasp(bs[0]):
            robot.place_on(tray)
        return
    bs = sorted(bs, key=lambda o: o.pos[1])
    L, R = bs[-1], bs[0]
    lp, rp = L.pos, R.pos

    # 1) stack the right bowl on the left bowl (on the table)
    for _ in range(3):
        tray, bs = scene()
        if pair(bs):
            break
        L = min(bs, key=lambda o: d2(o.pos, lp))
        R = min([o for o in bs if o is not L], key=lambda o: d2(o.pos, rp))
        if grasp(R):
            robot.place_on(L)

    # 2) move the stack (bottom bowl) into the tray
    for _ in range(3):
        tray, bs = scene()
        p = pair(bs)
        bottom = p[0] if p else min(bs, key=lambda o: d2(o.pos, lp))
        if in_tray(bottom, tray):
            break
        if grasp(bottom):
            robot.place_on(tray)

    # 3) make sure the right bowl ended up on the left bowl in the tray
    for _ in range(3):
        tray, bs = scene()
        p = pair(bs)
        if p and in_tray(p[0], tray):
            break
        inside = [o for o in bs if in_tray(o, tray)]
        if not inside:
            break
        base = min(inside, key=lambda o: o.pos[2])
        others = [o for o in bs if o is not base]
        if not others:
            break
        top = min(others, key=lambda o: d2(o.pos, base.pos))
        if grasp(top):
            robot.place_on(base)
