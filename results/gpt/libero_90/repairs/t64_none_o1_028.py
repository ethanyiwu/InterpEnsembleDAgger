def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    right_pos = tuple(right.pos)
    tx, ty, _ = tray.pos

    robot.grasp(left)
    robot.place_on(tray)

    base = min(
        (o for o in robot.objects()
         if o.category == "bowl" and tuple(o.pos) != right_pos),
        key=lambda o: (o.pos[0] - tx) ** 2 + (o.pos[1] - ty) ** 2,
    )
    robot.grasp(right)
    robot.place_on(base)
