def program(robot):
    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def dist(o, p):
        return math.hypot(o.pos[0] - p[0], o.pos[1] - p[1]) + abs(o.pos[2] - p[2])

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def on(a, b):
        return (math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1]) < max(b.size[0], b.size[1]) / 2
                and a.pos[2] > b.pos[2] + 0.005)

    def moved():
        g = robot.gripper_pos()
        return min(bowls(), key=lambda o: dist(o, g)).pos

    def free_spot(held, t):
        others = [o for o in robot.objects() if o is not held]
        best, bd = None, -1
        for x in (-0.15, -0.05, 0.05, 0.15):
            for y in (-0.3, -0.15, 0.0, 0.15, 0.3):
                if (abs(x - t.pos[0]) < t.size[0] / 2 + 0.08
                        and abs(y - t.pos[1]) < t.size[1] / 2 + 0.08):
                    continue
                m = min(math.hypot(o.pos[0] - x, o.pos[1] - y) for o in others)
                if m > bd:
                    best, bd = (x, y), m
        return best

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    rp, lp = bs[0].pos, bs[-1].pos
    for i in range(12):
        t = tray()
        objs = bowls()
        r = min(objs, key=lambda o: dist(o, rp))
        l = min([o for o in objs if o is not r], key=lambda o: dist(o, lp))
        rp, lp = r.pos, l.pos
        if in_tray(r, t) and on(l, r):
            break
        try:
            if not in_tray(r, t) and (on(l, r) or in_tray(l, t)):
                x, y = free_spot(l, t)
                robot.grasp(l)
                robot.place_at(x, y)
                lp = moved()
            elif not in_tray(r, t):
                robot.grasp(r)
                if i % 2 == 0:
                    robot.place_on(t)
                else:
                    robot.place_at(t.pos[0], t.pos[1])
                rp = moved()
            else:
                robot.grasp(l)
                robot.place_on(r)
                lp = moved()
        except PrimitiveError:
            pass
