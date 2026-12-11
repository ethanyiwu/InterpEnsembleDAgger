def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    right = bs[0]
    robot.grasp(right)
    robot.place_on(tray())

    for _ in range(4):
        t = tray()
        bs = bowls()
        base = min(bs, key=lambda o: d(o, t))
        other = max(bs, key=lambda o: d(o, t))
        if not in_tray(base, t):
            robot.grasp(base)
            robot.place_on(t)
            continue
        if in_tray(other, t) and d(other, base) < 0.03 and other.pos[2] > base.pos[2]:
            break
        robot.grasp(other)
        robot.place_on(base)
