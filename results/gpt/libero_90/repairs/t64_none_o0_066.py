def program(robot):
    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    bowls = sorted(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: o.pos[1],
    )
    stationary = [tuple(o.pos) for o in bowls[:-1]]

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    remaining = [o for o in robot.objects() if o.category == "bowl"]
    for i, pos in enumerate(stationary):
        match = min(range(len(remaining)), key=lambda j: math.dist(remaining[j].pos, pos))
        bowl = remaining.pop(match)
        if i == 0:
            right = bowl

    robot.grasp(right)
    robot.place_on(remaining[0])
