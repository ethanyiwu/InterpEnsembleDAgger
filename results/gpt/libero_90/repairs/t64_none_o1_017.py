def program(robot):
    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    tray = next(obj for obj in objects if obj.category == "tray")
    stationary_positions = [bowl.pos for bowl in bowls[:-1]]

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    remaining = [obj for obj in robot.objects() if obj.category == "bowl"]
    stationary_bowls = []
    for pos in stationary_positions:
        nearest = min(range(len(remaining)),
                      key=lambda i: math.dist(remaining[i].pos, pos))
        stationary_bowls.append(remaining.pop(nearest))

    robot.grasp(stationary_bowls[0])
    robot.place_on(remaining[0])
