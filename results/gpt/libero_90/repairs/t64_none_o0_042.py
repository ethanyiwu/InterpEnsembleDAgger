def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    stationary_positions = [o.pos for o in bowls[:-1]]

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda o: math.dist(o.pos, stationary_positions[0]))
    bowls.remove(right)
    for pos in stationary_positions[1:]:
        bowls.remove(min(bowls, key=lambda o: math.dist(o.pos, pos)))

    robot.grasp(right)
    robot.place_on(bowls[0])
