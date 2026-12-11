def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: o.pos[1],
    )
    right_pos = tuple(bowls[0].pos)
    tray = next(o for o in objects if o.category == "tray")
    tx, ty, _ = tray.pos

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = sorted(
        (o for o in robot.objects() if o.category == "bowl"),
        key=lambda o: sum((a - b) ** 2 for a, b in zip(o.pos, right_pos)),
    )
    base = min(
        bowls[1:],
        key=lambda o: (o.pos[0] - tx) ** 2 + (o.pos[1] - ty) ** 2,
    )
    robot.grasp(bowls[0])
    robot.place_on(base)
