def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def get_tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def d2(a, p):
        return (a.pos[0] - p[0]) ** 2 + (a.pos[1] - p[1]) ** 2

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    right, left = bs[0], bs[-1]

    # Put the left bowl in the tray (once).
    pick(left)
    robot.place_on(get_tray())

    # Identify the bowl now in/near the tray as the base, the other as the one to stack.
    tray = get_tray()
    bs = bowls()
    base = min(bs, key=lambda o: d2(o, tray.pos))
    others = [o for o in bs if o is not base]
    top = min(others, key=lambda o: d2(o, right.pos)) if others else right

    # Stack the right bowl on the left bowl (once).
    pick(top)
    robot.place_on(base)
