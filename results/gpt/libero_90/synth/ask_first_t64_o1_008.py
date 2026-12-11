def program(robot):
    objects = robot.objects()
    right, left = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    tray = next(obj for obj in objects if obj.category == "tray")
    rx, ry, _ = right.pos

    robot.grasp(left)
    robot.place_on(tray)

    right, left = sorted(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: (obj.pos[0] - rx)**2 + (obj.pos[1] - ry)**2,
    )
    robot.grasp(right)
    robot.place_on(left)
