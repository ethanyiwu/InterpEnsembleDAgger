def program(robot):
    objs = robot.objects()
    bowls = sorted([o for o in objs if o.category == "bowl"], key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objs if o.category == "tray")

    def pick(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return
            except PrimitiveError:
                pass
        robot.grasp(o)

    pick(right)
    robot.place_on(left)
    pick(left)
    robot.place_on(tray)
