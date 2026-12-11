def program(robot):
    import math

    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    left_pos, tray_xy = left.pos, tray.pos[:2]
    stationary = {obj.pos for obj in bowls[1:]}

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    left = min(bowls, key=lambda obj: math.dist(obj.pos, left_pos))
    right = min(
        (obj for obj in bowls if obj is not left),
        key=lambda obj: (obj.pos in stationary, math.dist(obj.pos[:2], tray_xy)),
    )
    robot.grasp(left)
    robot.place_on(right)
