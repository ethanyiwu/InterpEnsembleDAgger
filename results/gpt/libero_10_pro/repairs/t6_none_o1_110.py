def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug"
         and "white" in o.description.lower().split()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    px, py, _ = plate.pos
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min(
        (o for o in objects if o.category == "plate"),
        key=lambda o: (o.pos[0] - px)**2 + (o.pos[1] - py)**2,
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    px, py, _ = plate.pos
    dx, dy, _ = pudding.size
    right_y = py - max(0.18, (plate.size[1] + dy) / 2 + 0.03)
    spots = []

    for offset in (0, -0.03, 0.03, -0.06, 0.06, -0.09, 0.09):
        if abs(offset) >= (plate.size[0] + dx) / 2:
            continue
        x, y = px + offset, right_y
        blocked = []
        for obj in objects:
            if obj is plate or obj is pudding:
                continue
            ox, oy, _ = obj.pos
            if abs(x - ox) < (dx + obj.size[0]) / 2 + 0.015:
                clearance = (dy + obj.size[1]) / 2 + 0.015
                blocked.append((oy + clearance, oy - clearance))
        for upper, lower in sorted(blocked, reverse=True):
            if lower < y < upper:
                y = lower
        spots.append((py - y + 2 * abs(offset), x, y))

    _, x, y = min(spots)
    robot.grasp(pudding)
    robot.place_at(x, y)
