def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    for _ in range(10):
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
                robot.grasp(lo)
                robot.place_on(t)
            elif inside and outside:
                robot.grasp(outside[0])
                robot.place_on(min(inside, key=lambda o: o.pos[2]))
            elif inside:
                robot.grasp(left)
                robot.place_on(right)
            else:
                robot.grasp(right)
                robot.place_on(t)
        except PrimitiveError:
            continue
