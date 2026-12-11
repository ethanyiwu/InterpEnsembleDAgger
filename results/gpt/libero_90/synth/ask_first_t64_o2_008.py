def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"]
    right = min(bowls, key=lambda o: o.pos[1])
    left = max(bowls, key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")

    robot.grasp(left)
    robot.place_on(tray)

    tx, ty, _ = tray.pos
    left_in_tray = min(
        (o for o in robot.objects() if o.category == "bowl"),
        key=lambda o: (o.pos[0] - tx) ** 2 + (o.pos[1] - ty) ** 2,
    )
    robot.grasp(right)
    robot.place_on(left_in_tray)
