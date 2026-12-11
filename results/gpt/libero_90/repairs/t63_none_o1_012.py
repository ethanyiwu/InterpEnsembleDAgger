def program(robot):
    import math

    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    stationary_positions = [o.pos for o in bowls[1:]]

    robot.grasp(bowls[0])
    robot.place_on(tray)

    remaining = [o for o in robot.objects() if o.category == "bowl"]
    for pos in stationary_positions:
        index = min(range(len(remaining)),
                    key=lambda i: math.dist(remaining[i].pos, pos))
        left = remaining.pop(index)

    robot.grasp(left)
    robot.place_on(remaining[0])
