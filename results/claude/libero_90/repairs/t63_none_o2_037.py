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

    def move(o, dest):
        try:
            robot.grasp(o)
            if isinstance(dest, tuple):
                robot.place_at(dest[0], dest[1])
            else:
                robot.place_on(dest)
        except PrimitiveError:
            pass

    def free_spots(t, exclude):
        others = [p for p in robot.objects() if p is not exclude]
        spots = [(x / 100, y / 100) for x in range(-20, 21, 5) for y in range(-30, 31, 5)
                 if not (abs(x / 100 - t.pos[0]) < t.size[0] / 2 + 0.06
                         and abs(y / 100 - t.pos[1]) < t.size[1] / 2 + 0.06)]
        return spots, others

    def clear_around(target):
        t = tray()
        for o in robot.objects():
            if o.category in ("bowl", "tray") or d(o.pos, target.pos) > 0.14:
                continue
            spots, others = free_spots(t, o)
            s = max(spots, key=lambda s: min(d(s, p.pos) for p in others))
            move(o, s)

    def relocate(o):
        t = tray()
        spots, others = free_spots(t, o)
        good = [s for s in spots if min(d(s, p.pos) for p in others) > 0.12] or spots
        s = min(good, key=lambda s: d(s, t.pos))
        move(o, s)

    def tray_spots(t):
        cx, cy = t.pos[0], t.pos[1]
        return [t, (cx, cy)] + [(cx + dx * t.size[0] / 5, cy + dy * t.size[1] / 6)
                                for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1))]

    # Stage 1: get the right bowl (or an existing stack) into the tray.
    for i in range(14):
        t = tray()
        bs = bowls()
        if any(in_tray(o, t) for o in bs):
            break
        a, b = bs[0], bs[1]
        if d(a.pos, b.pos) < 0.06:
            target = a if a.pos[2] <= b.pos[2] else b
        else:
            target = sorted(bs, key=lambda o: o.pos[1])[0 if i < 10 else 1]
        old = target.pos
        sp = tray_spots(t)
        move(target, sp[i % len(sp)])
        if stuck(old) and not any(in_tray(o, tray()) for o in bowls()):
            clear_around(target)
            if i % 3 == 2:
                relocate(target)

    # Stage 2: stack the other bowl on the bowl in the tray.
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
        move(l, r if i % 2 == 0 else (r.pos[0], r.pos[1]))
        if stuck(old):
            clear_around(l)
            if i % 3 == 2:
                relocate(l)
