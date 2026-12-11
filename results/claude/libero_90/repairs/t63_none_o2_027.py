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
    exp = {"r": bs[0].pos, "l": bs[-1].pos}

    def pair():
        a, b = bowls()[:2]
        if d(a.pos, b.pos) < 0.06 and abs(a.pos[2] - b.pos[2]) > 0.003:
            return (a, b) if a.pos[2] < b.pos[2] else (b, a)
        if (d(a.pos, exp["r"]) + d(b.pos, exp["l"])
                <= d(b.pos, exp["r"]) + d(a.pos, exp["l"])):
            return a, b
        return b, a

    offsets = [(0, 0), (0.05, 0), (-0.05, 0), (0, 0.03), (0, -0.03)]

    def put_in_tray(t, k):
        if k % 2 == 0:
            robot.place_on(t)
        else:
            dx, dy = offsets[(k // 2) % len(offsets)]
            robot.place_at(t.pos[0] + dx, t.pos[1] + dy)

    fails = 0
    k = 0
    for _ in range(20):
        r, l = pair()
        t = tray()
        stacked = d(r.pos, l.pos) < 0.06
        if stacked and in_tray(r, t) and in_tray(l, t):
            break
        try:
            if stacked:
                # Carry the stack into the tray.
                try:
                    robot.grasp(r)
                    key = "r"
                except PrimitiveError:
                    robot.grasp(l)
                    key = "l"
                put_in_tray(t, k)
                k += 1
                exp[key] = t.pos
            elif in_tray(r, t):
                robot.grasp(l)
                robot.place_on(r)
                exp["l"] = r.pos
            elif fails < 2:
                # Right bowl into tray first, then stack.
                robot.grasp(r)
                put_in_tray(t, k)
                k += 1
                exp["r"] = t.pos
                r2, _ = pair()
                if not in_tray(r2, tray()):
                    fails += 1
            else:
                # Stack on the table first, then carry the stack.
                robot.grasp(l)
                robot.place_on(r)
                exp["l"] = r.pos
        except PrimitiveError:
            fails += 1
