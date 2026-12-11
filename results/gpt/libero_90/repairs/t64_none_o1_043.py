def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    right_start = tuple(bowls[0].pos)
    stationary = {tuple(o.pos) for o in bowls[:-1]}
    tray_xy = tuple(tray.pos[:2])

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = sorted((o for o in robot.objects() if o.category == "bowl"),
                   key=lambda o: math.dist(o.pos, right_start))
    right = bowls.pop(0)
    left = min(bowls, key=lambda o: (tuple(o.pos) in stationary,
                                   math.dist(o.pos[:2], tray_xy)))
    robot.grasp(right)
    robot.place_on(left)
