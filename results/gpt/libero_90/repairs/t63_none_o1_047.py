def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    stationary = [(b.description, tuple(b.pos)) for b in reversed(bowls[1:])]
    start = tuple(right.pos)
    x, y, z = tray.pos
    dx, dy, dz = tray.size

    for attempt in range(3):
        bx, by, bz = right.pos
        if abs(bx - x) <= dx / 2 and abs(by - y) <= dy / 2 and bz >= z - dz / 2:
            break

        robot.grasp(right)
        if attempt == 0:
            robot.place_on(tray)
        else:
            robot.place_at(x, y)

        remaining = [b for b in robot.objects() if b.category == "bowl"]
        for i, (description, pos) in enumerate(stationary):
            match = min((j for j, b in enumerate(remaining)
                         if b.description == description),
                        key=lambda j: math.dist(remaining[j].pos, pos))
            bowl = remaining.pop(match)
            if i == 0:
                left = bowl
        right = remaining[0]

        # The simulator may report the original pose until the program ends.
        if attempt == 0 and tuple(right.pos) == start:
            break

    robot.grasp(left)
    robot.place_on(right)
