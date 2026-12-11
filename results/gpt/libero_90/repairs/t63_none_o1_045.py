def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    stationary = [(b.description, tuple(b.pos)) for b in reversed(bowls[1:])]
    x, y, z = tray.pos
    dx, dy, dz = tray.size

    def in_tray(bowl):
        bx, by, bz = bowl.pos
        return (abs(bx - x) <= dx / 2 and abs(by - y) <= dy / 2
                and bz - bowl.size[2] / 2 > z - dz / 2)

    def locate_bowls():
        remaining = [b for b in robot.objects() if b.category == "bowl"]
        matched = []
        for description, pos in stationary:
            index = min((i for i, b in enumerate(remaining)
                         if b.description == description),
                        key=lambda i: math.dist(remaining[i].pos, pos))
            matched.append(remaining.pop(index))
        return remaining[0], matched[0]

    for attempt in range(3):
        if in_tray(right):
            break
        robot.grasp(right)
        if attempt == 0:
            robot.place_on(tray)
        else:
            robot.place_at(x, y)
        right, left = locate_bowls()

    if not in_tray(right):
        raise RuntimeError("The right bowl could not be placed in the tray")

    robot.grasp(left)
    robot.place_on(right)
