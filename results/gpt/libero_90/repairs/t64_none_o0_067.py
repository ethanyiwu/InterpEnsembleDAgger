def program(robot):
    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    right, *middle, left = sorted(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: o.pos[1],
    )
    stationary = [tuple(o.pos) for o in (right, *middle)]

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    matched = []
    for pos in stationary:
        index = min(range(len(bowls)), key=lambda i: math.dist(bowls[i].pos, pos))
        matched.append(bowls.pop(index))

    robot.grasp(matched[0])
    robot.place_on(bowls[0])
