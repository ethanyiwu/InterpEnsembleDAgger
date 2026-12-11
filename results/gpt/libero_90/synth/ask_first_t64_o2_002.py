def program(robot):
    objects = robot.objects()
    bowls = [obj for obj in objects if obj.category == "bowl"]
    right = min(bowls, key=lambda obj: obj.pos[1])
    left = max(bowls, key=lambda obj: obj.pos[1])
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(left)
    robot.place_on(tray)

    tx, ty, _ = tray.pos
    left = min(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: (obj.pos[0] - tx) ** 2 + (obj.pos[1] - ty) ** 2,
    )
    robot.grasp(right)
    robot.place_on(left)
