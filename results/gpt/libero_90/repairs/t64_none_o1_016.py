def program(robot):
    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    tray = next(obj for obj in objects if obj.category == "tray")
    stationary = [obj.pos for obj in bowls[:-1]]

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    remaining = [obj for obj in robot.objects() if obj.category == "bowl"]
    for i, pos in enumerate(stationary):
        nearest = min(range(len(remaining)),
                      key=lambda j: math.dist(remaining[j].pos, pos))
        bowl = remaining.pop(nearest)
        if i == 0:
            right = bowl

    robot.grasp(right)
    robot.place_on(remaining[0])
