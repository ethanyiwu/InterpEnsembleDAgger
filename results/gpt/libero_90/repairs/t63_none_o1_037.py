def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = [obj for obj in objects if obj.category == "bowl"]
    left = max(bowls, key=lambda obj: obj.pos[1])
    right = min(bowls, key=lambda obj: obj.pos[1])
    left_pos, right_pos = tuple(left.pos), tuple(right.pos)

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    left = min(bowls, key=lambda obj: math.dist(obj.pos, left_pos))
    others = [obj for obj in bowls if obj is not left]
    right = min(others, key=lambda obj: math.dist(obj.pos[:2], tray.pos[:2]))
    in_tray = all(
        abs(right.pos[i] - tray.pos[i]) <= tray.size[i] / 2 for i in (0, 1)
    )
    if not in_tray:
        right = min(others, key=lambda obj: math.dist(obj.pos, right_pos))

    robot.grasp(left)
    robot.place_on(right)
    if not in_tray:
        robot.grasp(right)
        robot.place_on(tray)
