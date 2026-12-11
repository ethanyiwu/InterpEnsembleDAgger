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

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    rp, lp = bs[0].pos, bs[-1].pos

    # Put the left (bottom) bowl into the tray.
    for i in range(3):
        lb = min(bowls(), key=lambda o: dp(o, lp))
        pick(lb)
        t = tray()
        if i == 0:
            robot.place_on(t)
        else:
            robot.place_at(t.pos[0], t.pos[1])
        lb = max(bowls(), key=lambda o: dp(o, rp))
        lp = lb.pos
        if in_tray(lb):
            break

    # Stack the right bowl on the left bowl.
    for _ in range(3):
        bl = bowls()
        l = min(bl, key=lambda o: dp(o, lp))
        others = [o for o in bl if o is not l]
        if not others:
            break
        r = max(others, key=lambda o: dp(o, lp))
        pick(r)
        robot.place_on(l)
        bl = sorted(bowls(), key=lambda o: o.pos[2])
        if (len(bl) >= 2 and dp(bl[-1], bl[0].pos) < 0.03 ** 2
                and bl[-1].pos[2] > bl[0].pos[2] + 0.005 and in_tray(bl[0])):
            break
        lp = min(bl, key=lambda o: dp(o, tray().pos)).pos
