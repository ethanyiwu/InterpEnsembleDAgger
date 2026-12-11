def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    stationary = {tuple(o.pos) for o in bowls[:-1]}
    x, y, _ = tray.pos

    robot.grasp(left)
    robot.place_on(tray)
    left = min((o for o in robot.objects() if o.category == "bowl"),
               key=lambda o: (tuple(o.pos) in stationary,
                              (o.pos[0] - x)**2 + (o.pos[1] - y)**2))
    robot.grasp(right)
    robot.place_on(left)
