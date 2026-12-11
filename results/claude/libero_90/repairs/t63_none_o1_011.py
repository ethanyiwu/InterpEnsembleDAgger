def program(robot):
    def scene():
        objs = robot.objects()
        return [o for o in objs if o.category == "bowl"], next(o for o in objs if o.category == "tray")

    def dist(o, x, y):
        return math.hypot(o.pos[0] - x, o.pos[1] - y)

    def in_tray(o, t):
        return abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2

    bowls, tray = scene()
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    lp = (left.pos[0], left.pos[1])
    rp = (right.pos[0], right.pos[1])

    # Step 1: stack left bowl on right bowl
    for _ in range(4):
        bowls, tray = scene()
        l = min(bowls, key=lambda o: dist(o, lp[0], lp[1]))
        rest = [o for o in bowls if o is not l]
        if not rest:
            break
        r = min(rest, key=lambda o: dist(o, rp[0], rp[1]))
        if dist(l, r.pos[0], r.pos[1]) < 0.05:
            break
        try:
            robot.grasp(l)
            robot.place_on(r)
            lp = rp
        except Exception:
            pass

    # Step 2: carry the stack (grasp the bottom bowl) into the tray
    for _ in range(4):
        bowls, tray = scene()
        if all(in_tray(o, tray) for o in bowls):
            break
        out = [o for o in bowls if not in_tray(o, tray)]
        c = min(out, key=lambda o: dist(o, rp[0], rp[1]))
        group = [o for o in out if dist(o, c.pos[0], c.pos[1]) < 0.05]
        b = min(group, key=lambda o: o.pos[2])
        try:
            robot.grasp(b)
            robot.place_on(tray)
        except Exception:
            pass
