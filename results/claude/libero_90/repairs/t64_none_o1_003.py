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

    bs = sorted([o for o in robot.objects() if o.category == "bowl"], key=lambda o: o.pos[1])
    right, left = bs[0], bs[-1]
    tray = next(o for o in robot.objects() if o.category == "tray")

    # Put the left (bottom) bowl in the tray first.
    pick(left)
    robot.place_on(tray)

    # Re-query to get the fresh pose of the bowl now in the tray, then stack the right bowl on it.
    bowls = [o for o in robot.objects() if o.category == "bowl"]
    bottom = min(bowls, key=lambda o: d2(o, tray))
    top = min(bowls, key=lambda o: d2(o, right))
    pick(top)
    robot.place_on(bottom)
