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

    # Stage 1: get the right bowl (or an existing stack) into the tray.
    for i in range(8):
        t = tray()
        bs = bowls()
        if any(in_tray(o, t) for o in bs):
            break
        a, b = bs[0], bs[1]
        if d(a.pos, b.pos) < 0.06:
            target = a if a.pos[2] <= b.pos[2] else b
        else:
            target = min(bs, key=lambda o: o.pos[1])
        try:
            robot.grasp(target)
            if i % 2 == 0:
                robot.place_on(t)
            else:
                robot.place_at(t.pos[0], t.pos[1])
        except PrimitiveError:
            pass

    # Stage 2: stack the other (left) bowl on the bowl in the tray.
    for i in range(8):
        t = tray()
        bs = bowls()
        inside = [o for o in bs if in_tray(o, t)]
        if not inside:
            break
        r = min(inside, key=lambda o: o.pos[2])
        l = next(o for o in bs if o is not r)
        if in_tray(l, t) and d(l.pos, r.pos) < 0.06:
            break
        try:
            robot.grasp(l)
            if i % 2 == 0:
                robot.place_on(r)
            else:
                robot.place_at(r.pos[0], r.pos[1])
        except PrimitiveError:
            pass
