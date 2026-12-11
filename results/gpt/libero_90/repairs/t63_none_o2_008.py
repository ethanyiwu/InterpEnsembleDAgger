def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")

    if any(abs(right.pos[i] - tray.pos[i]) > tray.size[i] / 2
           for i in range(2)):
        stationary = [tuple(b.pos) for b in bowls[1:]]
        robot.grasp(right)
        robot.place_on(tray)

        remaining = [o for o in robot.objects() if o.category == "bowl"]
        for pos in stationary:
            matched = min(remaining, key=lambda b: math.dist(b.pos, pos))
            remaining = [b for b in remaining if b is not matched]
        right, left = remaining[0], matched

    robot.grasp(left)
    robot.place_on(right)
