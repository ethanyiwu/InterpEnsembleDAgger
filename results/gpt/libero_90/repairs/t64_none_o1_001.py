def program(robot):
    objects = robot.objects()
    bowls = [obj for obj in objects if obj.category == "bowl"]
    left = max(bowls, key=lambda obj: obj.pos[1])
    right_pos = min(bowls, key=lambda obj: obj.pos[1]).pos
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    right = min(bowls, key=lambda obj: math.dist(obj.pos, right_pos))
    left = min(
        (obj for obj in bowls if obj is not right),
        key=lambda obj: math.dist(obj.pos[:2], tray.pos[:2]),
    )
    robot.grasp(right)
    robot.place_on(left)
