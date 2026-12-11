def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")

    fits = all(
        abs(right.pos[i] - tray.pos[i]) + max(left.size[i], right.size[i]) / 2
        <= tray.size[i] / 2
        for i in (0, 1)
    )
    if not fits or right.pos[2] < tray.pos[2] - tray.size[2] / 2:
        left_pos = left.pos
        robot.grasp(right)
        robot.place_on(tray)

        bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
        left = min(bowls, key=lambda obj: math.dist(obj.pos, left_pos))
        right = min(
            (obj for obj in bowls if obj is not left),
            key=lambda obj: math.dist(obj.pos[:2], tray.pos[:2]),
        )

    robot.grasp(left)
    robot.place_on(right)
