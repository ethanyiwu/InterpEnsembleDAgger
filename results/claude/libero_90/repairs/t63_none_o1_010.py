def program(robot):
    def scene():
        objs = robot.objects()
        return [o for o in objs if o.category == "bowl"], next(o for o in objs if o.category == "tray")

    def dist(o, x, y):
        return math.hypot(o.pos[0] - x, o.pos[1] - y)

    def in_tray(o, t):
        return dist(o, t.pos[0], t.pos[1]) < max(t.size[0], t.size[1]) / 2

    bowls, tray = scene()
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    rp = [right.pos[0], right.pos[1]]
    lp = [left.pos[0], left.pos[1]]

    # Stack left bowl on right bowl first, then carry the stack into the tray
    for _ in range(8):
        bowls, tray = scene()
        c = min(bowls, key=lambda o: dist(o, rp[0], rp[1]))
        group = [o for o in bowls if dist(o, c.pos[0], c.pos[1]) < 0.03]
        b = min(group, key=lambda o: o.pos[2])
        others = [o for o in bowls if o is not b]
        if not others:
            break
        t = min(others, key=lambda o: dist(o, lp[0], lp[1]))
        stacked = dist(t, b.pos[0], b.pos[1]) < 0.03 and t.pos[2] > b.pos[2] + 0.01
        try:
            if stacked:
                if in_tray(b, tray):
                    break
                robot.grasp(b)
                robot.place_on(tray)
                rp[0], rp[1] = tray.pos[0], tray.pos[1]
                lp[0], lp[1] = tray.pos[0], tray.pos[1]
            else:
                robot.grasp(t)
                robot.place_on(b)
                lp[0], lp[1] = b.pos[0], b.pos[1]
        except Exception:
            pass
