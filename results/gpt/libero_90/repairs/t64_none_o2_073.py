def program(robot):
    import math

    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    tray = next(obj for obj in objects if obj.category == "tray")
    stationary_positions = [obj.pos for obj in bowls[:-1]]

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    right = min(bowls, key=lambda obj: math.dist(obj.pos, stationary_positions[0]))
    left = max(
        (obj for obj in bowls if obj is not right),
        key=lambda obj: min(math.dist(obj.pos, pos) for pos in stationary_positions),
    )
    robot.grasp(right)
    robot.place_on(left)
