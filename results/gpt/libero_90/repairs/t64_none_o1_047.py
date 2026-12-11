def program(robot):
    objects = robot.objects()
    right, *_, left = sorted(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: o.pos[1],
    )
    tray = next(o for o in objects if o.category == "tray")
    source = left.pos[:2]

    robot.grasp(right)
    robot.place_on(left)
    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    upper = min(bowls, key=lambda o: math.dist(o.pos[:2], source))
    if math.dist(upper.pos[:2], source) < min(
        right.size[0] / 2, math.dist(upper.pos[:2], tray.pos[:2])
    ):
        base = min(
            (o for o in bowls if o is not upper),
            key=lambda o: math.dist(o.pos[:2], tray.pos[:2]),
        )
        robot.grasp(upper)
        robot.place_on(base)
