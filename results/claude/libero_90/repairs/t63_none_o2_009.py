def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def to_tray(o, t, use_at):
        robot.grasp(o)
        if use_at:
            robot.place_at(t.pos[0], t.pos[1])
        else:
            robot.place_on(t)

    use_at = False
    fails = 0
    for _ in range(12):
        t = tray()
        bs = bowls()
        lo = min(bs, key=lambda o: o.pos[2])
        hi = max(bs, key=lambda o: o.pos[2])
        stacked = (hi.pos[2] - lo.pos[2] > 0.01
                   and math.hypot(hi.pos[0] - lo.pos[0], hi.pos[1] - lo.pos[1]) < 0.05)
        inside = [o for o in bs if in_tray(o, t)]
        outside = [o for o in bs if not in_tray(o, t)]
        by_y = sorted(bs, key=lambda o: o.pos[1])
        right, left = by_y[0], by_y[-1]
        try:
            if stacked:
                if not outside:
                    break
                moved = lo
                to_tray(lo, t, use_at)
            elif inside and outside:
                moved = None
                robot.grasp(outside[0])
                robot.place_on(min(inside, key=lambda o: o.pos[2]))
            elif inside or fails >= 2:
                moved = None
                robot.grasp(left)
                robot.place_on(right)
            else:
                moved = right
                to_tray(right, t, use_at)
        except PrimitiveError:
            continue
        if moved is not None:
            t = tray()
            after = [o for o in bowls() if o.description == moved.description]
            if not any(in_tray(o, t) for o in after):
                use_at = not use_at
                fails += 1
