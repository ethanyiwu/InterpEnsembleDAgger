def program(robot):
    objects = robot.objects()
    right, left = sorted(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: o.pos[1]
    )
    tray = next(o for o in objects if o.category == "tray")
    robot.grasp(left)
    robot.place_on(tray)
    robot.grasp(right)
    robot.place_on(left)
