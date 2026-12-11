def program(robot):
    objects = robot.objects()
    right, *_, left = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    tray = next(obj for obj in objects if obj.category == "tray")
    move_stack = any(
        abs(right.pos[i] - tray.pos[i]) + max(right.size[i], left.size[i]) / 2
        > tray.size[i] / 2
        for i in (0, 1)
    )

    robot.grasp(left)
    robot.place_on(right)
    if move_stack:
        robot.grasp(right)
        robot.place_on(tray)
