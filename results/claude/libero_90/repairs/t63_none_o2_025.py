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

    def pair():
        bs = bowls()
        a, b = bs[0], bs[1]
        if is_stacked(a, b):
            l, r = (a, b) if a.pos[2] > b.pos[2] else (b, a)
        else:
            l = min(bs, key=lambda o: math.dist(o.pos[:2], lp[:2]))
            r = b if l is a else a
        return r, l

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    lp = bs[-1].pos
    offsets = [(0, 0), (0.05, 0), (-0.05, 0), (0, 0.03), (0, -0.03)]
    fails = 0

    for _ in range(25):
        r, l = pair()
        t = tray()
        stacked = is_stacked(l, r) and l.pos[2] > r.pos[2] + 0.005
        if in_tray(r, t) and in_tray(l, t) and stacked:
            break
        try:
            if not in_tray(r, t):
                if is_stacked(l, r):
                    robot.grasp(l)
                    robot.place_at(lp[0], lp[1])
                else:
                    robot.grasp(r)
                    if fails % 2 == 0:
                        robot.place_on(t)
                    else:
                        dx, dy = offsets[(fails // 2) % len(offsets)]
                        robot.place_at(t.pos[0] + dx, t.pos[1] + dy)
                    r2, _ = pair()
                    if not in_tray(r2, tray()):
                        fails += 1
            else:
                robot.grasp(l)
                robot.place_on(r)
        except PrimitiveError:
            fails += 1
