def program(robot):
    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def d2(a, b):
        return (a.pos[0] - b.pos[0]) ** 2 + (a.pos[1] - b.pos[1]) ** 2

    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray_now():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    right, left = bs[0], bs[-1]
    rpos = right.pos

    # Put the left (bottom) bowl in the tray first.
    pick(left)
    robot.place_on(tray_now())
    t = tray_now()
    if not any(in_tray(o, t) for o in bowls()):
        lb = min(bowls(), key=lambda o: (o.pos[0] - left.pos[0]) ** 2 + (o.pos[1] - left.pos[1]) ** 2)
        pick(lb)
        robot.place_at(t.pos[0], t.pos[1])

    # Stack the right bowl on the left bowl (now in the tray).
    for _ in range(3):
        bl = bowls()
        r = min(bl, key=lambda o: (o.pos[0] - rpos[0]) ** 2 + (o.pos[1] - rpos[1]) ** 2)
        t = tray_now()
        others = [o for o in bl if o is not r]
        if not others:
            break
        l = min(others, key=lambda o: d2(o, t))
        pick(r)
        robot.place_on(l)
        bl = bowls()
        if len(bl) >= 2 and d2(bl[0], bl[1]) < 0.03 ** 2:
            break
        rpos = min(bl, key=lambda o: -o.pos[2]).pos if bl else rpos
