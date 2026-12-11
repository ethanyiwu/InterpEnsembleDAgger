def program(robot):
    import math

    objects = robot.objects()
    right, *others = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    tray = next(obj for obj in objects if obj.category == "tray")
    stationary = [bowl.pos for bowl in others]
    left_pos = stationary[-1]

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    right = max(bowls, key=lambda bowl: (
        min(math.dist(bowl.pos, pos) for pos in stationary),
        -math.dist(bowl.pos[:2], tray.pos[:2]),
    ))
    left = min(
        (bowl for bowl in bowls if bowl is not right),
        key=lambda bowl: math.dist(bowl.pos, left_pos),
    )
    robot.grasp(left)
    robot.place_on(right)
