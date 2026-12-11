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

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    rp, lp = bs[0].pos, bs[-1].pos
    spare = lp
    for i in range(15):
        t = tray()
        objs = bowls()
        r = min(objs, key=lambda o: dist(o, rp))
        l = min([o for o in objs if o is not r], key=lambda o: dist(o, lp))
        rp, lp = r.pos, l.pos
        if in_tray(r, t) and on(l, r):
            break
        try:
            if not in_tray(r, t) and (on(l, r) or in_tray(l, t)):
                robot.grasp(l)
                robot.place_at(spare[0], spare[1])
                lp = (spare[0], spare[1], r.pos[2])
            elif not in_tray(r, t):
                robot.grasp(r)
                if i % 2 == 0:
                    robot.place_on(t)
                else:
                    robot.place_at(t.pos[0], t.pos[1])
                rp = t.pos
            else:
                robot.grasp(l)
                robot.place_on(r)
                lp = (r.pos[0], r.pos[1], r.pos[2] + 0.03)
        except PrimitiveError:
            pass
