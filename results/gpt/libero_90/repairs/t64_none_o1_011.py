def program(robot):
    objects = robot.objects()
    right, left = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(right)
    robot.place_on(left)
    robot.grasp(left)
    robot.place_on(tray)
