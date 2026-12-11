def program(robot):
    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def dp(o, p):
        return (o.pos[0] - p[0]) ** 2 + (o.pos[1] - p[1]) ** 2

    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o):
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def stacked(bl):
        bl = sorted(bl, key=lambda o: o.pos[2])
        return (len(bl) >= 2 and dp(bl[-1], bl[0].pos) < 0.03 ** 2
                and bl[-1].pos[2] > bl[0].pos[2] + 0.005
                and in_tray(bl[0]) and in_tray(bl[-1]))

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    rp = bs[0].pos   # right bowl = smallest y
    lp = bs[-1].pos  # left bowl = largest y

    # 1) Put the left (bottom) bowl into the tray first.
    for _ in range(3):
        bl = bowls()
        if any(in_tray(o) for o in bl):
            break
        lb = min(bl, key=lambda o: dp(o, lp))
        pick(lb)
        robot.place_on(tray())

    # 2) Stack the right bowl onto the bowl in the tray.
    for _ in range(3):
        bl = bowls()
        if stacked(bl):
            break
        inside = [o for o in bl if in_tray(o)]
        if inside:
            base = min(inside, key=lambda o: o.pos[2])
        else:
            base = min(bl, key=lambda o: dp(o, lp))
        others = [o for o in bl if o is not base and o.pos != base.pos]
        if not others:
            break
        top = min(others, key=lambda o: dp(o, rp))
        pick(top)
        robot.place_on(base)
