def program(robot):
    objects = robot.objects()
    left, right = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: (obj.pos[1], obj.pos[0]),
    )
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(left)
    robot.place_on(right)
    robot.grasp(right)
    robot.place_on(tray)
