def program(robot):
    import math

    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    stationary = [tuple(b.pos) for b in bowls[:-1]]

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda b: math.dist(b.pos, stationary[0]))
    left = max((b for b in bowls if b is not right),
               key=lambda b: min(math.dist(b.pos, p) for p in stationary))
    robot.grasp(right)
    robot.place_on(left)
