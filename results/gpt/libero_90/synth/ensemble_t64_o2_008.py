def program(robot):
    objects = robot.objects()
    left, right = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
        reverse=True,
    )
    tray = next(obj for obj in objects if obj.category == "tray")
    right_pos = right.pos

    robot.grasp(left)
    robot.place_on(tray)

    right, left = sorted(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: math.dist(obj.pos, right_pos),
    )
    robot.grasp(right)
    robot.place_on(left)
