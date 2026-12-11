def program(robot):
    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    bowls = [o for o in objects if o.category == "bowl"]
    right_pos = min(bowls, key=lambda o: o.pos[1]).pos
    left = max(bowls, key=lambda o: o.pos[1])

    robot.grasp(left)
    robot.place_on(tray)

    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    right, *others = sorted(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: math.dist(o.pos, right_pos),
    )
    left = min(others, key=lambda o: math.dist(o.pos[:2], tray.pos[:2]))
    robot.grasp(right)
    robot.place_on(left)
