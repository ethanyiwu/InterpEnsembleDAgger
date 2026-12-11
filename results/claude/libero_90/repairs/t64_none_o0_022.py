def program(robot):
    def scene():
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        return tray, [o for o in objs if o.category == "bowl"]

    def dist(a, p):
        return math.hypot(a.pos[0] - p[0], a.pos[1] - p[1])

    def in_tray(o, tray):
        return (abs(o.pos[0] - tray.pos[0]) < tray.size[0] / 2 + 0.01 and
                abs(o.pos[1] - tray.pos[1]) < tray.size[1] / 2 + 0.01)

    def pick(p, exclude=None):
        for _ in range(4):
            _, bs = scene()
            cands = [o for o in bs if exclude is None or dist(o, exclude) > 0.03] or bs
            o = min(cands, key=lambda b: dist(b, p))
            try:
                robot.grasp(o)
            except PrimitiveError:
                continue
            _, bs2 = scene()
            if any(b.pos[2] > o.pos[2] + 0.02 for b in bs2):
                return True
        return False

    tray, bowls = scene()
    if len(bowls) < 2:
        if bowls:
            pick(bowls[0].pos)
            robot.place_on(tray)
        return
    bowls = sorted(bowls, key=lambda o: o.pos[1])
    right_pos, left_pos = bowls[0].pos, bowls[-1].pos

    puts = [
        lambda t: robot.place_on(t),
        lambda t: robot.place_at(t.pos[0], t.pos[1]),
        lambda t: robot.place_at(t.pos[0], t.pos[1] - t.size[1] / 4),
        lambda t: robot.place_at(t.pos[0], t.pos[1] + t.size[1] / 4),
    ]

    # Step 1: put the left bowl into the tray (verify, retry with fallbacks).
    for k in range(len(puts)):
        tray, bs = scene()
        if any(in_tray(o, tray) for o in bs):
            break
        pick(left_pos)
        puts[k](tray)

    # Step 2: stack the right bowl on the bowl in the tray (verify, retry).
    for k in range(4):
        tray, bs = scene()
        inside = [o for o in bs if in_tray(o, tray)]
        if not inside:
            pick(left_pos)
            puts[k % len(puts)](tray)
            continue
        base = min(inside, key=lambda o: o.pos[2])
        others = [o for o in bs if o is not base]
        if not others:
            return
        if any(dist(o, base.pos) < 0.05 and o.pos[2] > base.pos[2] + 0.005 for o in others):
            return
        pick(right_pos, exclude=base.pos)
        if k % 2 == 0:
            robot.place_on(base)
        else:
            robot.place_at(base.pos[0], base.pos[1])
