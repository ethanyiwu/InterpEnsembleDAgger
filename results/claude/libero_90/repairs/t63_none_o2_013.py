def program(robot):
    def state():
        objs = robot.objects()
        t = next(o for o in objs if o.category == "tray")
        return t, [o for o in objs if o.category == "bowl"]

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def is_stacked(bs):
        return len(bs) >= 2 and math.hypot(bs[0].pos[0] - bs[1].pos[0],
                                           bs[0].pos[1] - bs[1].pos[1]) < 0.06

    def score(t, bs):
        return 2 * sum(1 for o in bs if in_tray(o, t)) + (1 if is_stacked(bs) else 0)

    fails = 0
    for _ in range(16):
        t, bs = state()
        stacked = is_stacked(bs)
        inside = [o for o in bs if in_tray(o, t)]
        outside = [o for o in bs if not in_tray(o, t)]
        if stacked and not outside:
            break
        s = score(t, bs)
        by_y = sorted(bs, key=lambda o: o.pos[1])
        if stacked:
            src, dst = min(bs, key=lambda o: o.pos[2]), t
        elif inside and outside:
            src, dst = outside[0], inside[0]
        elif inside:
            src, dst = by_y[-1], by_y[0]
        elif fails == 0:
            src, dst = by_y[-1], by_y[0]
        else:
            src, dst = (by_y[0] if fails < 5 else by_y[-1]), t
        try:
            robot.grasp(src)
            if fails % 2 == 1:
                robot.place_at(dst.pos[0], dst.pos[1])
            else:
                robot.place_on(dst)
        except PrimitiveError:
            pass
        t, bs = state()
        if score(t, bs) <= s:
            fails += 1
