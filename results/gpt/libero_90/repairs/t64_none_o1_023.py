def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right_pos = tuple(bowls[0].pos)
    tray = next(o for o in objects if o.category == "tray")
    x, y, _ = tray.pos

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    right, *others = sorted(
        (o for o in robot.objects() if o.category == "bowl"),
        key=lambda o: sum((a - b)**2 for a, b in zip(o.pos, right_pos)),
    )
    left = min(others, key=lambda o: (o.pos[0] - x)**2 + (o.pos[1] - y)**2)
    robot.grasp(right)
    robot.place_on(left)
