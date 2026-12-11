def program(robot):
    import math

    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, left = bowls[0], bowls[-1]

    in_tray = all(
        abs(right.pos[i] - tray.pos[i]) + right.size[i] / 2
        <= tray.size[i] / 2 + 0.002
        for i in (0, 1)
    ) and right.pos[2] - right.size[2] / 2 >= tray.pos[2] - tray.size[2] / 2 - 0.002

    if not in_tray:
        stationary = [tuple(bowl.pos) for bowl in bowls[1:]]
        robot.grasp(right)
        robot.place_on(tray)
        bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
        right = max(bowls, key=lambda bowl: min(
            math.dist(bowl.pos, pos) for pos in stationary
        ))
        left = min(
            (bowl for bowl in bowls if bowl is not right),
            key=lambda bowl: math.dist(bowl.pos, stationary[-1]),
        )

    robot.grasp(left)
    robot.place_on(right)
