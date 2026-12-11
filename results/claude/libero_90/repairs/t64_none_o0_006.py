def program(robot):
    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    objs = robot.objects()
    tray = next(o for o in objs if o.category == "tray")
    bs = sorted([o for o in objs if o.category == "bowl"], key=lambda o: o.pos[1])
    right, left = bs[0], bs[-1]

    # Put the left bowl in the tray.
    pick(left)
    robot.place_on(tray)

    # Stack the right bowl on the left bowl (now in the tray).
    pick(right)
    robot.place_on(left)
