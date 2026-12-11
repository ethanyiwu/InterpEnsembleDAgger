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

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    last = {"r": bs[0].pos, "l": bs[-1].pos}

    def pair():
        a, b = bowls()[:2]
        if d(a.pos, b.pos) < 0.06 and abs(a.pos[2] - b.pos[2]) > 0.003:
            return (a, b) if a.pos[2] < b.pos[2] else (b, a)
        if (d(a.pos, last["r"]) + d(b.pos, last["l"])
                <= d(b.pos, last["r"]) + d(a.pos, last["l"])):
            return a, b
        return b, a

    for i in range(16):
        r, l = pair()
        t = tray()
        stacked = d(r.pos, l.pos) < 0.06
        if stacked and in_tray(r, t) and in_tray(l, t):
            break
        try:
            if in_tray(r, t) and not stacked:
                robot.grasp(l)
                if i % 2 == 0:
                    robot.place_on(r)
                else:
                    robot.place_at(r.pos[0], r.pos[1])
            else:
                if stacked:
                    try:
                        robot.grasp(r)
                    except PrimitiveError:
                        robot.grasp(l)
                else:
                    robot.grasp(r)
                if i % 2 == 0:
                    robot.place_on(t)
                else:
                    robot.place_at(t.pos[0], t.pos[1])
        except PrimitiveError:
            pass
        r2, l2 = pair()
        last = {"r": r2.pos, "l": l2.pos}
