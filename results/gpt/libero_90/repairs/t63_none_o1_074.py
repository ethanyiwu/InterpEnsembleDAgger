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
    ) and right.pos[2] - right.size[2] / 2 >= (
        tray.pos[2] - tray.size[2] / 2 - 0.002
    )

    if not in_tray:
        stationary_positions = [bowl.pos for bowl in bowls[1:]]
        robot.grasp(right)
        robot.place_on(tray)

        remaining = [obj for obj in robot.objects() if obj.category == "bowl"]
        for pos in stationary_positions:
            index = min(
                range(len(remaining)),
                key=lambda i: math.dist(remaining[i].pos, pos),
            )
            left = remaining.pop(index)
        right = remaining[0]

    robot.grasp(left)
    robot.place_on(right)
