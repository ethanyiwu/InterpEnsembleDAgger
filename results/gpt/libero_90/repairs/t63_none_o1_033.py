def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = [obj for obj in objects if obj.category == "bowl"]
    left_pos = max(bowls, key=lambda obj: obj.pos[1]).pos
    right = min(bowls, key=lambda obj: obj.pos[1])

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    left = min(bowls, key=lambda obj: sum((a - b)**2 for a, b in zip(obj.pos, left_pos)))
    x, y, _ = tray.pos
    right = min(
        (obj for obj in bowls if obj is not left),
        key=lambda obj: (obj.pos[0] - x)**2 + (obj.pos[1] - y)**2,
    )
    robot.grasp(left)
    robot.place_on(right)
