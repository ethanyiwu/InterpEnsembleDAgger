def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    right, left = bs[0], bs[-1]

    robot.grasp(right)
    robot.place_on(tray())

    for _ in range(3):
        t = tray()
        bs = bowls()
        inside = [o for o in bs if in_tray(o, t)]
        outside = [o for o in bs if not in_tray(o, t)]
        if not outside:
            lo = min(bs, key=lambda o: o.pos[2])
            hi = max(bs, key=lambda o: o.pos[2])
            if hi.pos[2] - lo.pos[2] > 0.01:
                break
            robot.grasp(hi)
            robot.place_on(lo)
            continue
        if not inside:
            base = min(outside, key=lambda o: o.pos[1])
            robot.grasp(base)
            robot.place_on(t)
            continue
        base = min(inside, key=lambda o: o.pos[2])
        try:
            robot.grasp(outside[0])
        except PrimitiveError:
            continue
        robot.place_on(base)
