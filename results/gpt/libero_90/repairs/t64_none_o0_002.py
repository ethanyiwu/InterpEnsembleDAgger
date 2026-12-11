def program(robot):
    objects = robot.objects()
    bowls = [obj for obj in objects if obj.category == "bowl"]
    left = max(bowls, key=lambda obj: obj.pos[1])
    right = min(bowls, key=lambda obj: obj.pos[1])
    tray = next(obj for obj in objects if obj.category == "tray")
    right_pos = right.pos
    x, y, _ = tray.pos

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    right = min(bowls, key=lambda obj: sum(
        (a - b)**2 for a, b in zip(obj.pos, right_pos)
    ))
    left = min(
        (obj for obj in bowls if obj is not right),
        key=lambda obj: (obj.pos[0] - x)**2 + (obj.pos[1] - y)**2,
    )
    robot.grasp(right)
    robot.place_on(left)
