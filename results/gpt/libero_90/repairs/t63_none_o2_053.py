def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")

    if any(
        abs(right.pos[i] - tray.pos[i]) + max(right.size[i], left.size[i]) / 2
        > tray.size[i] / 2
        for i in (0, 1)
    ):
        stationary = [bowl.pos for bowl in bowls[1:]]
        robot.grasp(right)
        robot.place_on(tray)

        bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
        right = max(
            bowls,
            key=lambda bowl: min(math.dist(bowl.pos, pos) for pos in stationary),
        )
        left = min(
            (bowl for bowl in bowls if bowl is not right),
            key=lambda bowl: math.dist(bowl.pos, stationary[-1]),
        )

    robot.grasp(left)
    robot.place_on(right)
