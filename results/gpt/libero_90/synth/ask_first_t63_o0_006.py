def program(robot):
    objects = robot.objects()
    right, left = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    tray = next(obj for obj in objects if obj.category == "tray")
    x, y, z = left.pos

    robot.grasp(right)
    robot.place_on(tray)

    left, right = sorted(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: (
            (obj.pos[0] - x)**2 + (obj.pos[1] - y)**2 + (obj.pos[2] - z)**2
        ),
    )
    robot.grasp(left)
    robot.place_on(right)
