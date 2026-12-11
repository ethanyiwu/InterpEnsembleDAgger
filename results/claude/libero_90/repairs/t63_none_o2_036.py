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

    def stuck(old):
        return any(d(o.pos, old) < 0.005 and abs(o.pos[2] - old[2]) < 0.005 for o in bowls())

    def clear_around(target):
        t = tray()
        for o in robot.objects():
            if o.category in ("bowl", "tray") or d(o.pos, target.pos) > 0.14:
                continue
            others = [p for p in robot.objects() if p is not o]
            spots = [(x / 100, y / 100) for x in range(-20, 21, 5) for y in range(-30, 31, 5)
                     if not (abs(x / 100 - t.pos[0]) < t.size[0] / 2 + 0.06
                             and abs(y / 100 - t.pos[1]) < t.size[1] / 2 + 0.06)]
            s = max(spots, key=lambda s: min(d(s, p.pos) for p in others))
            try:
                robot.grasp(o)
                robot.place_at(s[0], s[1])
            except PrimitiveError:
                pass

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
        old = target.pos
        try:
            robot.grasp(target)
            if i % 2 == 0:
                robot.place_on(t)
            else:
                robot.place_at(t.pos[0], t.pos[1])
        except PrimitiveError:
            pass
        if stuck(old) and not any(in_tray(o, tray()) for o in bowls()):
            clear_around(target)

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
        old = l.pos
        try:
            robot.grasp(l)
            if i % 2 == 0:
                robot.place_on(r)
            else:
                robot.place_at(r.pos[0], r.pos[1])
        except PrimitiveError:
            pass
        if stuck(old):
            clear_around(l)
