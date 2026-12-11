def program(robot):
    objects = robot.objects()
    right, left = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    tray = next(obj for obj in objects if obj.category == "tray")
    x, y, _ = tray.pos
    left_x, left_y, _ = left.pos

    robot.grasp(right)
    robot.place_at(x, y)

    left, right = sorted(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: (obj.pos[0] - left_x) ** 2 + (obj.pos[1] - left_y) ** 2,
    )
    robot.grasp(left)
    robot.place_on(right)
