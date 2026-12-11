def program(robot):
    objects = robot.objects()
    right, *_, left = sorted(
        (o for o in objects if o.category == "bowl"), key=lambda o: o.pos[1]
    )
    tray = next(o for o in objects if o.category == "tray")

    if any(abs(p - t) > d / 2
           for p, t, d in zip(right.pos[:2], tray.pos, tray.size)):
        left_pos = left.pos
        robot.grasp(right)
        robot.place_on(tray)

        bowls = [o for o in robot.objects() if o.category == "bowl"]
        left = min(bowls, key=lambda o: math.dist(o.pos, left_pos))
        right = min(
            (o for o in bowls if o is not left),
            key=lambda o: math.dist(o.pos[:2], tray.pos[:2]),
        )

    robot.grasp(left)
    robot.place_on(right)
