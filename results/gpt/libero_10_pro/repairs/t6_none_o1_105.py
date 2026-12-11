def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug"
         and "white" in o.description.lower().split()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    px, py, _ = plate.pos
    dx, dy, _ = pudding.size
    gap = 0.015
    start_y = py - (max(plate.size[1], mug.size[1]) + dy) / 2 - gap
    obstacles = [o for o in objects if o is not mug and o is not pudding and o is not plate]
    spots = []

    for offset in (0, -0.03, 0.03, -0.06, 0.06, -0.09, 0.09):
        if abs(offset) >= (plate.size[0] + dx) / 2:
            continue
        x, y = px + offset, start_y
        blocked = []
        for obj in obstacles:
            if abs(x - obj.pos[0]) < (dx + obj.size[0]) / 2 + gap:
                clearance = (dy + obj.size[1]) / 2 + gap
                blocked.append((obj.pos[1] + clearance, obj.pos[1] - clearance))
        for upper, lower in sorted(blocked, reverse=True):
            if lower < y < upper:
                y = lower
        spots.append((py - y + 2 * abs(offset), x, y))

    _, x, y = min(spots)
    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(x, y)
