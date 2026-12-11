def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")

    fits = all(
        abs(right.pos[i] - tray.pos[i]) + max(left.size[i], right.size[i]) / 2
        <= tray.size[i] / 2 for i in (0, 1)
    )
    bottom = tray.pos[2] - tray.size[2] / 2
    rim = tray.pos[2] + tray.size[2] / 2

    if not (fits and bottom <= right.pos[2] <= rim + right.size[2] / 2):
        left_pos = left.pos
        stationary = {o.pos for o in bowls if o is not right}
        robot.grasp(right)
        robot.place_on(tray)

        bowls = [o for o in robot.objects() if o.category == "bowl"]
        left = min(bowls, key=lambda o: math.dist(o.pos, left_pos))
        right = min(
            (o for o in bowls if o is not left),
            key=lambda o: (o.pos in stationary, math.dist(o.pos[:2], tray.pos[:2])),
        )

    robot.grasp(left)
    robot.place_on(right)
