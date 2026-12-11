def program(robot):
    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    left = bowls.pop()
    stationary = [tuple(o.pos) for o in bowls]

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    base = max(bowls, key=lambda o: min(math.dist(o.pos, p) for p in stationary))
    right = min((o for o in bowls if o is not base),
                key=lambda o: math.dist(o.pos, stationary[0]))
    robot.grasp(right)
    robot.place_on(base)
