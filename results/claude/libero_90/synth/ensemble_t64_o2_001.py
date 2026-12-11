def program(robot):
    objs = robot.objects()
    bowls = sorted([o for o in objs if o.category == "bowl"], key=lambda o: o.pos[1])
    # "left"/"right" are from the viewer's perspective (facing the robot), so they are mirrored in robot y.
    left, right = bowls[0], bowls[-1]
    tray = next(o for o in objs if o.category == "tray")

    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    pick(left)
    robot.place_on(tray)
    pick(right)
    robot.place_on(left)
