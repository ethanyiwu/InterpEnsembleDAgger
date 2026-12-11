def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug"
         and "white" in o.description.lower().split()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    plate_pos = tuple(plate.pos)
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    px, py, _ = plate.pos
    dx, dy, _ = pudding.size
    gap = 0.006
    edge = (plate.size[1] + dy) / 2
    preferred = max(0.11, edge + 0.02)
    blockers = sorted((o for o in objects if o is not pudding),
                      key=lambda o: o.pos[1] + o.size[1] / 2, reverse=True)

    spots = []
    for offset in (0, -0.03, 0.03, -0.06, 0.06, -0.09, 0.09):
        if abs(offset) >= (plate.size[0] + dx) / 2:
            continue
        x = px + offset
        for distance in (preferred, edge + gap):
            y = py - distance
            for o in blockers:
                ox, oy, _ = o.pos
                clearance = (dy + o.size[1]) / 2 + gap
                if (abs(x - ox) < (dx + o.size[0]) / 2 + gap
                        and oy - clearance < y < oy + clearance):
                    y = oy - clearance
            spots.append((abs(py - y - preferred) + 2 * abs(offset), x, y))

    _, x, y = min(spots)
    robot.grasp(pudding)
    robot.place_at(x, y)
