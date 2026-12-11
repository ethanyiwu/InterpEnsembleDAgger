def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    stationary = [tuple(o.pos) for o in bowls[1:]]

    robot.grasp(bowls[0])
    robot.place_on(tray)

    current = [o for o in robot.objects() if o.category == "bowl"]
    for pos in stationary:
        i = min(range(len(current)), key=lambda i: math.dist(current[i].pos, pos))
        left = current.pop(i)

    robot.grasp(left)
    robot.place_on(current[0])
