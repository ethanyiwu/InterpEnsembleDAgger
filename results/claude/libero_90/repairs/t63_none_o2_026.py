def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def is_stacked(a, b):
        return math.dist(a.pos[:2], b.pos[:2]) < 0.06

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    lp = bs[-1].pos

    def pair():
        a, b = bowls()[:2]
        if is_stacked(a, b) and abs(a.pos[2] - b.pos[2]) > 0.005:
            return (b, a) if a.pos[2] > b.pos[2] else (a, b)
        l = min((a, b), key=lambda o: math.dist(o.pos[:2], lp[:2]))
        return (b if l is a else a), l

    def put_in_tray(t, k):
        if k % 2 == 0:
            robot.place_on(t)
        else:
            dx, dy = offsets[(k // 2) % len(offsets)]
            robot.place_at(t.pos[0] + dx, t.pos[1] + dy)

    offsets = [(0, 0), (0.05, 0), (-0.05, 0), (0, 0.03), (0, -0.03)]
    fails = 0

    for _ in range(30):
        r, l = pair()
        t = tray()
        stacked = is_stacked(l, r) and l.pos[2] > r.pos[2] + 0.005
        if in_tray(r, t) and in_tray(l, t) and stacked:
            break
        try:
            if in_tray(r, t):
                robot.grasp(l)
                robot.place_on(r)
            elif fails < 4:
                # Strategy A: right bowl into tray first, then stack.
                if is_stacked(l, r):
                    robot.grasp(l)
                    robot.place_at(lp[0], lp[1])
                else:
                    robot.grasp(r)
                    put_in_tray(t, fails)
                    r2, _ = pair()
                    if not in_tray(r2, tray()):
                        fails += 1
            else:
                # Strategy B: stack on the table, then carry the stack.
                if not stacked:
                    robot.grasp(l)
                    robot.place_on(r)
                else:
                    try:
                        robot.grasp(r)
                    except PrimitiveError:
                        robot.grasp(l)
                    put_in_tray(t, fails)
                    fails += 1
        except PrimitiveError:
            fails += 1
