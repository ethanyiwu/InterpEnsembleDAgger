def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    stationary_positions = [bowl.pos for bowl in bowls[:-1]]

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    remaining = [o for o in robot.objects() if o.category == "bowl"]
    stationary_bowls = []
    for pos in stationary_positions:
        bowl = min(remaining, key=lambda o: math.dist(o.pos, pos))
        stationary_bowls.append(bowl)
        remaining.remove(bowl)

    robot.grasp(stationary_bowls[0])
    robot.place_on(remaining[0])
