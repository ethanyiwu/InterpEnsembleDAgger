def program(robot):
    import math

    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    stationary = [bowl.pos for bowl in bowls[:-1]]

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    remaining = [o for o in robot.objects() if o.category == "bowl"]
    matched = []
    for pos in stationary:
        index = min(range(len(remaining)),
                    key=lambda i: math.dist(remaining[i].pos, pos))
        matched.append(remaining.pop(index))

    robot.grasp(matched[0])
    robot.place_on(remaining[0])
