def program(robot):
    objs = robot.objects()
    bowls = sorted([o for o in objs if o.category == "bowl"], key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objs if o.category == "tray")

    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def dist2(a, b):
        return (a.pos[0] - b.pos[0]) ** 2 + (a.pos[1] - b.pos[1]) ** 2

    # Put the left bowl in the tray first, then stack the right bowl on it there.
    pick(left)
    robot.place_on(tray)

    objs = robot.objects()
    tray = next(o for o in objs if o.category == "tray")
    bowls = [o for o in objs if o.category == "bowl"]
    left = min(bowls, key=lambda o: dist2(o, tray))
    right = max(bowls, key=lambda o: dist2(o, tray))

    pick(right)
    robot.place_on(left)
