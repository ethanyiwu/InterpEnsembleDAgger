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

    tray, bowls = scene()
    bowls = sorted(bowls, key=lambda o: o.pos[1])
    if len(bowls) < 2:
        if bowls and grasp(bowls[0]):
            robot.place_on(tray)
        return
    r0, lp = bowls[0].pos, bowls[-1].pos

    def find():
        tray, bs = scene()
        l = min(bs, key=lambda o: d2(o.pos, lp))
        r = min([o for o in bs if o is not l], key=lambda o: d2(o.pos, r0))
        return tray, r, l

    def stacked(r, l):
        return d2(r.pos, l.pos) < 0.04 ** 2 and r.pos[2] > l.pos[2] + 0.005

    tray_offs = [None, (0.0, 0.0), (-0.04, 0.0), (0.04, 0.0), (0.0, 0.02),
                 (0.0, -0.02)]
    nt = ns = 0
    for _ in range(14):
        tray, r, l = find()
        if in_tray(l, tray):
            if stacked(r, l) and in_tray(r, tray):
                return
            if ns >= 6:
                return
            if not grasp(r):
                return
            if ns % 2 == 0:
                robot.place_on(l)
            else:
                robot.place_at(l.pos[0], l.pos[1])
            ns += 1
        else:
            if nt >= len(tray_offs):
                return
            if stacked(r, l):
                # right bowl ended up on the left one outside the tray: undo
                if not grasp(r):
                    return
                robot.place_at(r0[0], r0[1])
                continue
            if not grasp(l):
                return
            off = tray_offs[nt]
            nt += 1
            if off is None:
                robot.place_on(tray)
            else:
                robot.place_at(tray.pos[0] + off[0], tray.pos[1] + off[1])
            tray, bs = scene()
            rr = min(bs, key=lambda o: d2(o.pos, r.pos))
            lp = max([o for o in bs if o is not rr] or bs,
                     key=lambda o: d2(o.pos, r.pos)).pos
