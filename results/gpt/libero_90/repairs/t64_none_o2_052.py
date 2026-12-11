def program(robot):
    import math

    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    right_pos = right.pos
    stationary = [o.pos for o in bowls[:-1]]

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda o: math.dist(o.pos, right_pos))
    left = max(
        (o for o in bowls if o is not right),
        key=lambda o: (min(math.dist(o.pos, p) for p in stationary),
                       -math.dist(o.pos[:2], tray.pos[:2])),
    )
    robot.grasp(right)
    robot.place_on(left)
