def program(robot):
    objs = robot.objects()
    bowls = sorted([o for o in objs if o.category == "bowl"], key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objs if o.category == "tray")

    def try_grasp(obj, tries=3):
        for _ in range(tries):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    try_grasp(left)
    robot.place_on(right)
    try_grasp(right)
    robot.place_on(tray)
