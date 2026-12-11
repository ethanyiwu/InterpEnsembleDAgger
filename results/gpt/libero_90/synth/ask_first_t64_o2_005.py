def program(robot):
    objects = robot.objects()
    bowls = [obj for obj in objects if obj.category == "bowl"]
    right = min(bowls, key=lambda obj: obj.pos[1])
    left = max(bowls, key=lambda obj: obj.pos[1])
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(left)
    robot.place_on(tray)

    x, y, _ = tray.pos
    base = min(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: (obj.pos[0] - x) ** 2 + (obj.pos[1] - y) ** 2,
    )
    robot.grasp(right)
    robot.place_on(base)
