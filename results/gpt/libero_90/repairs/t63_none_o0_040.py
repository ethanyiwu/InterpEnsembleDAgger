def program(robot):
    import math

    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    stationary_positions = [obj.pos for obj in bowls[1:]]
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(right)
    robot.place_on(tray)
    right = max(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: min(math.dist(obj.pos, pos) for pos in stationary_positions),
    )
    robot.grasp(left)
    robot.place_on(right)
