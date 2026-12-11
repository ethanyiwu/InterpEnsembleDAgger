def program(robot):
    objects = robot.objects()
    right, *_, left = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    tray = next(obj for obj in objects if obj.category == "tray")

    if any(abs(right.pos[i] - tray.pos[i]) > tray.size[i] / 2
           for i in (0, 1)):
        robot.grasp(right)
        robot.place_on(tray)

    robot.grasp(left)
    robot.place_on(right)
