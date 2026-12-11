def program(robot):
    objects = robot.objects()
    right, left = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: (obj.pos[1], obj.pos[0]),
    )
    tray = next(obj for obj in objects if obj.category == "tray")
    right_x, right_y, _ = right.pos
    tray_x, tray_y, _ = tray.pos

    robot.grasp(right)
    robot.place_on(left)

    bottom, top = sorted(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: obj.pos[2],
    )
    robot.grasp(top)
    robot.place_at(right_x, right_y)
    robot.grasp(bottom)
    robot.place_on(tray)

    bottom, top = sorted(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: (obj.pos[0] - tray_x)**2 + (obj.pos[1] - tray_y)**2,
    )
    robot.grasp(top)
    robot.place_on(bottom)
