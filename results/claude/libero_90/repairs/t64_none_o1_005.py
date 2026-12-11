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

    # Put the left (bottom) bowl in the tray, verifying it actually got there.
    t0 = tray_now()
    tx, ty = t0.pos[0], t0.pos[1]
    q = t0.size[0] / 4
    spots = [None, (tx, ty), (tx - q, ty), (tx + q, ty), None]
    target = left
    for spot in spots:
        pick(target)
        if spot is None:
            robot.place_on(tray_now())
        else:
            robot.place_at(spot[0], spot[1])
        t = tray_now()
        bl = bowls()
        if any(in_tray(o, t) for o in bl):
            break
        target = min(bl, key=lambda o: d2(o, left))

    # Stack the remaining bowl on the bowl in the tray, verifying it got there.
    for _ in range(3):
        t = tray_now()
        bl = bowls()
        bottom = min(bl, key=lambda o: d2(o, t))
        others = [o for o in bl if o is not bottom and not in_tray(o, t)]
        if not others:
            break
        top = min(others, key=lambda o: d2(o, right))
        pick(top)
        robot.place_on(bottom)
