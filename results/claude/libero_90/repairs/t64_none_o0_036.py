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

    def stacked(r, l):
        return d2(r.pos, l.pos) < 0.04 ** 2 and r.pos[2] > l.pos[2] + 0.005

    tray, bowls = scene()
    bowls = sorted(bowls, key=lambda o: o.pos[1])
    if len(bowls) < 2:
        if bowls and grasp(bowls[0]):
            robot.place_on(tray)
        return
    st = {"r": bowls[0].pos, "l": bowls[-1].pos}

    def find(fixed):
        other = "l" if fixed == "r" else "r"
        tray, bs = scene()
        a = min(bs, key=lambda o: d2(o.pos, st[fixed]))
        b = min([o for o in bs if o is not a], key=lambda o: d2(o.pos, st[other]))
        r, l = (a, b) if fixed == "r" else (b, a)
        if stacked(l, r):
            r, l = l, r
        st["r"], st["l"] = r.pos, l.pos
        return tray, r, l

    offs = [None, (0.0, 0.0), (-0.04, 0.0), (0.04, 0.0), (0.0, 0.02), (0.0, -0.02)]

    def to_tray(k):
        off = offs[k % len(offs)]
        if off is None:
            robot.place_on(tray)
        else:
            robot.place_at(tray.pos[0] + off[0], tray.pos[1] + off[1])

    tray, r, l = find("r")
    # Phase 1: move the left bowl into the tray (only if not already stacked)
    if not stacked(r, l):
        for k in range(3):
            if in_tray(l, tray):
                break
            if not grasp(l):
                break
            to_tray(k)
            tray, r, l = find("r")

    if in_tray(l, tray):
        # Phase 2: stack right bowl on left bowl inside the tray
        for k in range(6):
            if stacked(r, l) and in_tray(r, tray):
                return
            if not grasp(r):
                return
            if k % 2 == 0:
                robot.place_on(l)
            else:
                robot.place_at(l.pos[0], l.pos[1])
            tray, r, l = find("l")
        return

    # Fallback: stack in place first, then carry the stack into the tray
    k = 0
    for _ in range(10):
        if stacked(r, l):
            if in_tray(l, tray) and in_tray(r, tray):
                return
            if not grasp(l):
                return
            to_tray(k)
            k += 1
            tray, r, l = find("r")
        else:
            if not grasp(r):
                return
            robot.place_on(l)
            tray, r, l = find("l")
