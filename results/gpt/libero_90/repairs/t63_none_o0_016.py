def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1], reverse=True)
    tray = next(o for o in objects if o.category == "tray")
    right = bowls.pop()
    stationary = [tuple(b.pos) for b in bowls]

    robot.grasp(right)
    robot.place_on(tray)

    remaining = [o for o in robot.objects() if o.category == "bowl"]
    for i, pos in enumerate(stationary):
        bowl = min(remaining, key=lambda o: math.dist(o.pos, pos))
        remaining.remove(bowl)
        if i == 0:
            left = bowl

    robot.grasp(left)
    robot.place_on(remaining[0])
