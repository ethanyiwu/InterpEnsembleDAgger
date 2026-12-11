def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    left_pos = tuple(left.pos)
    tx, ty, _ = tray.pos

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    left = min(bowls, key=lambda o: sum(
        (a - b) ** 2 for a, b in zip(o.pos, left_pos)))
    base = min((o for o in bowls if o is not left),
               key=lambda o: (o.pos[0] - tx) ** 2 + (o.pos[1] - ty) ** 2)

    robot.grasp(left)
    robot.place_on(base)
