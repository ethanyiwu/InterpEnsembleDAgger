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
    L, R = bs[-1].pos, bs[0].pos

    def assign():
        bs = bowls()
        return min(((a, b) for a in bs for b in bs if a is not b),
                   key=lambda p: math.dist(p[0].pos, L) + math.dist(p[1].pos, R))

    alt = False
    for i in range(12):
        l, r = assign()
        t = tray()
        before = (l.pos, r.pos)
        try:
            if d(r.pos, l.pos) < 0.06:
                bottom, top = (r, l) if r.pos[2] <= l.pos[2] else (l, r)
                if in_tray(bottom, t) and in_tray(top, t):
                    break
                try:
                    robot.grasp(bottom)
                except PrimitiveError:
                    robot.grasp(top)
                robot.place_on(t)
            elif alt and not in_tray(r, t):
                robot.grasp(r)
                robot.place_on(t)
            else:
                robot.grasp(l)
                robot.place_on(r)
        except PrimitiveError:
            pass
        l, r = assign()
        if math.dist(l.pos, before[0]) < 0.01 and math.dist(r.pos, before[1]) < 0.01:
            alt = not alt
        L, R = l.pos, r.pos
