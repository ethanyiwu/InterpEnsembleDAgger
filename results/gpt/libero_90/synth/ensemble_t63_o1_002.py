def program(robot):
    objects = robot.objects()
    left, right = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
        reverse=True,
    )
    tray = next(obj for obj in objects if obj.category == "tray")
    left_pos = tuple(left.pos)

    robot.grasp(right)
    robot.place_on(tray)

    left, right = sorted(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: sum((a - b) ** 2 for a, b in zip(obj.pos, left_pos)),
    )
    robot.grasp(left)
    robot.place_on(right)
