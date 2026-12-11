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

    mode = 0
    for _ in range(20):
        r, l = pair()
        t = tray()
        stacked = d(r.pos, l.pos) < 0.06
        if stacked and in_tray(r, t) and in_tray(l, t):
            break
        before = [o.pos for o in bowls()]
        try:
            if stacked:
                try:
                    robot.grasp(r)
                except PrimitiveError:
                    robot.grasp(l)
                if mode == 0:
                    robot.place_on(t)
                else:
                    robot.place_at(t.pos[0], t.pos[1])
            elif in_tray(r, t) or mode == 0:
                robot.grasp(l)
                robot.place_on(r)
            else:
                robot.grasp(r)
                robot.place_on(t)
        except PrimitiveError:
            pass
        moved = any(min(math.dist(o.pos, p) for p in before) > 0.01
                    for o in bowls())
        if not moved:
            mode ^= 1
        r2, l2 = pair()
        last = {"r": r2.pos, "l": l2.pos}
