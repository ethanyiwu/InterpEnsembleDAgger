def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    stationary_positions = [tuple(o.pos) for o in bowls[:-1]]

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    stationary_bowls = []
    for pos in stationary_positions:
        closest = min(range(len(bowls)), key=lambda i: math.dist(bowls[i].pos, pos))
        stationary_bowls.append(bowls.pop(closest))

    robot.grasp(stationary_bowls[0])
    robot.place_on(bowls[0])
