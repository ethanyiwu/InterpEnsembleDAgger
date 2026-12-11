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
    orig = sorted(tuple(o.pos) for o in bs)

    def unchanged():
        return sorted(tuple(o.pos) for o in bowls()) == orig

    # Put the left (bottom) bowl in the tray.
    t0 = tray_now()
    for spot in [None, (t0.pos[0], t0.pos[1])]:
        pick(left)
        if spot is None:
            robot.place_on(tray_now())
        else:
            robot.place_at(spot[0], spot[1])
        if unchanged() or any(in_tray(o, tray_now()) for o in bowls()):
            break

    # Stack the right bowl on the left bowl.
    for _ in range(3):
        pick(right)
        robot.place_on(left)
        bl = bowls()
        if unchanged() or (len(bl) >= 2 and d2(bl[0], bl[1]) < 0.03 ** 2):
            break
