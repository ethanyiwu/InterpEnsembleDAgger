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
    try:
        robot.grasp(left)
        robot.place_on(right)
    except PrimitiveError:
        pass

    tries = 0
    for _ in range(6):
        t = tray()
        bs = bowls()
        inside = [o for o in bs if in_tray(o, t)]
        outside = [o for o in bs if not in_tray(o, t)]
        lo = min(bs, key=lambda o: o.pos[2])
        hi = max(bs, key=lambda o: o.pos[2])
        stacked = hi.pos[2] - lo.pos[2] > 0.01
        try:
            if not outside:
                if stacked:
                    break
                robot.grasp(hi)
                robot.place_on(lo)
            elif inside:
                robot.grasp(outside[0])
                robot.place_on(min(inside, key=lambda o: o.pos[2]))
            elif not stacked:
                a, b = sorted(bs, key=lambda o: o.pos[1])[0], sorted(bs, key=lambda o: o.pos[1])[-1]
                robot.grasp(b)
                robot.place_on(a)
            else:
                robot.grasp(lo)
                if tries % 2 == 0:
                    robot.place_on(t)
                else:
                    robot.place_at(t.pos[0], t.pos[1])
                tries += 1
        except PrimitiveError:
            continue
