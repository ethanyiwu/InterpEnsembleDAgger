def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    right, *_, left = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda bowl: bowl.pos[1],
    )

    right_in_tray = all(
        abs(right.pos[i] - tray.pos[i]) + right.size[i] / 2
        <= tray.size[i] / 2 + 0.002
        for i in (0, 1)
    ) and right.pos[2] - right.size[2] / 2 >= (
        tray.pos[2] - tray.size[2] / 2 - 0.002
    )

    if not right_in_tray:
        robot.grasp(right)
        robot.place_on(tray)

    robot.grasp(left)
    robot.place_on(right)
