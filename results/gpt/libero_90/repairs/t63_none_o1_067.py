def program(robot):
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
        right = max(
            (obj for obj in robot.objects() if obj.category == "bowl"),
            key=lambda obj: min(
                sum((a - b) ** 2 for a, b in zip(obj.pos, pos))
                for pos in stationary
            ),
        )

    robot.grasp(left)
    robot.place_on(right)
