def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = [obj for obj in objects if obj.category == "bowl"]
    right = min(bowls, key=lambda obj: obj.pos[1])
    left_pos = tuple(max(bowls, key=lambda obj: obj.pos[1]).pos)

    robot.grasp(right)
    robot.place_on(tray)

    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = [obj for obj in objects if obj.category == "bowl"]
    left = min(bowls, key=lambda obj: math.dist(obj.pos, left_pos))
    right = min(
        (obj for obj in bowls if obj is not left),
        key=lambda obj: math.dist(obj.pos[:2], tray.pos[:2]),
    )
    robot.grasp(left)
    robot.place_on(right)
