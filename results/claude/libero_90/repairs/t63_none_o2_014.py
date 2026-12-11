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
                                           bs[0].pos[1] - bs[1].pos[1]) < 0.07

    for _ in range(10):
        t, bs = state()
        inside = [o for o in bs if in_tray(o, t)]
        outside = [o for o in bs if not in_tray(o, t)]
        if not outside and is_stacked(bs):
            break
        by_y = sorted(bs, key=lambda o: o.pos[1])
        if is_stacked(bs):
            src, dst = min(bs, key=lambda o: o.pos[2]), t
        elif not inside:
            src, dst = by_y[0], t
        elif outside:
            src, dst = outside[0], inside[0]
        else:
            src, dst = by_y[-1], by_y[0]
        try:
            robot.grasp(src)
            robot.place_on(dst)
        except PrimitiveError:
            pass
