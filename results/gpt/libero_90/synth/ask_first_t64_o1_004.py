def program(robot):
    objects = robot.objects()
    bowls = [obj for obj in objects if obj.category == "bowl"]
    left = max(bowls, key=lambda obj: obj.pos[1])
    right = min(bowls, key=lambda obj: obj.pos[1])
    tray = next(obj for obj in objects if obj.category == "tray")
    rx, ry, _ = right.pos
    tx, ty, _ = tray.pos

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    left = min(bowls, key=lambda obj: (obj.pos[0] - tx)**2 + (obj.pos[1] - ty)**2)
    right = min(
        (obj for obj in bowls if obj is not left),
        key=lambda obj: (obj.pos[0] - rx)**2 + (obj.pos[1] - ry)**2,
    )
    robot.grasp(right)
    robot.place_on(left)
