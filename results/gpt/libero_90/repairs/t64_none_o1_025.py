def program(robot):
    objects = robot.objects()
    right, *_, left = sorted(
        (o for o in objects if o.category == "bowl"), key=lambda o: o.pos[1]
    )
    rx, ry, rz = right.pos
    tx, ty, _ = (tray := next(o for o in objects if o.category == "tray")).pos

    robot.grasp(left)
    robot.place_on(tray)

    right, *rest = sorted(
        (o for o in robot.objects() if o.category == "bowl"),
        key=lambda o: (o.pos[0] - rx)**2 + (o.pos[1] - ry)**2 + (o.pos[2] - rz)**2,
    )
    left = min(rest, key=lambda o: (o.pos[0] - tx)**2 + (o.pos[1] - ty)**2)
    robot.grasp(right)
    robot.place_on(left)
