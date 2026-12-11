def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    rx, ry, rz = bowls[0].pos
    tx, ty, _ = tray.pos

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    right, *others = sorted(
        (o for o in robot.objects() if o.category == "bowl"),
        key=lambda o: (o.pos[0] - rx)**2 + (o.pos[1] - ry)**2 + (o.pos[2] - rz)**2,
    )
    left = min(others, key=lambda o: (o.pos[0] - tx)**2 + (o.pos[1] - ty)**2)
    robot.grasp(right)
    robot.place_on(left)
