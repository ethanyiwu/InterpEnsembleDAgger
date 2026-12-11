def program(robot):
    import math

    objects = robot.objects()
    bowls = [obj for obj in objects if obj.category == "bowl"]
    left = max(bowls, key=lambda obj: obj.pos[1])
    right = min(bowls, key=lambda obj: obj.pos[1])
    tray = next(obj for obj in objects if obj.category == "tray")
    right_pos = right.pos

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
