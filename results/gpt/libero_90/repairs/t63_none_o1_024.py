def program(robot):
    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    bowls = [o for o in objects if o.category == "bowl"]
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])

    robot.grasp(right)
    robot.place_on(tray)

    x, y, _ = tray.pos
    right = min(
        (o for o in robot.objects() if o.category == "bowl"),
        key=lambda o: (o.pos[0] - x)**2 + (o.pos[1] - y)**2,
    )
    robot.grasp(left)
    robot.place_on(right)
