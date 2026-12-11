def program(robot):
    import math

    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    stationary = [b.pos for b in bowls[:-1]]

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    left = max(bowls, key=lambda b: (
        min(math.dist(b.pos, p) for p in stationary),
        -math.dist(b.pos[:2], tray.pos[:2]),
    ))
    right = min((b for b in bowls if b is not left),
                key=lambda b: math.dist(b.pos, stationary[0]))
    robot.grasp(right)
    robot.place_on(left)
