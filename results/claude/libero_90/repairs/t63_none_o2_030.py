def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def d(p, q):
        return math.dist(p[:2], q[:2])

    for i in range(10):
        bs = sorted(bowls(), key=lambda o: o.pos[1])
        r, l = bs[0], bs[-1]
        t = tray()
        stacked = d(r.pos, l.pos) < 0.06
        try:
            if not stacked:
                robot.grasp(l)
                robot.place_on(r)
            else:
                bottom, top = (r, l) if r.pos[2] <= l.pos[2] else (l, r)
                if in_tray(bottom, t) and in_tray(top, t):
                    break
                try:
                    robot.grasp(bottom)
                except PrimitiveError:
                    robot.grasp(top)
                robot.place_on(t)
        except PrimitiveError:
            pass
