def program(robot):
    objects = robot.objects()
    left, right = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
        reverse=True,
    )
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(right)
    robot.place_on(tray)

    right = next(
        obj for obj in robot.objects()
        if obj.category == "bowl" and obj.pos != left.pos
    )
    robot.grasp(left)
    robot.place_on(right)
