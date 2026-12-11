def program(robot):
    objects = robot.objects()
    right, left = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    tray = next(obj for obj in objects if obj.category == "tray")
    x, y, _ = right.pos

    robot.grasp(right)
    robot.place_on(tray)
    robot.grasp(left)
    robot.place_at(x, y)

    left, right = sorted(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: (obj.pos[0] - x)**2 + (obj.pos[1] - y)**2,
    )
    robot.grasp(left)
    robot.place_on(right)
