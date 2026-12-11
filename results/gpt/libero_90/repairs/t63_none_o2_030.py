def program(robot):
    objects = robot.objects()
    right, *others = sorted(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: o.pos[1],
    )
    left = others[-1]
    fixed = [o.pos for o in others]
    tray = next(o for o in objects if o.category == "tray")
    x, y = tray.pos[:2]
    dx, dy = (max(0, tray.size[i] - right.size[i]) / 4 for i in (0, 1))

    targets = iter((None, (x, y), (x - dx, y), (x + dx, y),
                    (x, y - dy), (x, y + dy)))
    while any(abs(right.pos[i] - tray.pos[i]) > tray.size[i] / 2
              for i in (0, 1)):
        target = next(targets, ())
        if target == ():
            raise RuntimeError("Could not seat the right bowl in the tray")
        robot.grasp(right)
        if target is None:
            robot.place_on(tray)
        else:
            robot.place_at(*target)

        bowls = [o for o in robot.objects() if o.category == "bowl"]
        for pos in fixed:
            index = min(range(len(bowls)), key=lambda i: math.dist(bowls[i].pos, pos))
            left = bowls.pop(index)
        right = bowls[0]

    robot.grasp(left)
    robot.place_on(right)
