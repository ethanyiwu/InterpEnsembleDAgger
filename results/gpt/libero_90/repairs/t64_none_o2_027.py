def program(robot):
    objects = robot.objects()
    right, *middle, left = sorted(
        (o for o in objects if o.category == "bowl"), key=lambda o: o.pos[1]
    )
    tray = next(o for o in objects if o.category == "tray")
    stationary = [tuple(o.pos) for o in (right, *middle)]

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    matched = []
    for pos in stationary:
        bowl = min(bowls, key=lambda o: math.dist(o.pos, pos))
        bowls.remove(bowl)
        matched.append(bowl)

    robot.grasp(matched[0])
    robot.place_on(bowls[0])
