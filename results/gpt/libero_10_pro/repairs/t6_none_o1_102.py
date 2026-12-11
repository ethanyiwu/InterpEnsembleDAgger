def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug"
         and "white" in o.description.lower().split()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    plate_pos = plate.pos
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())
    px, py, _ = plate.pos
    dx, dy, _ = pudding.size
    gap = 0.04
    right_distance = max(0.16, (plate.size[1] + dy) / 2 + gap)
    spots = []

    for offset in (0, -0.03, 0.03, -0.06, 0.06, -0.09, 0.09):
        if abs(offset) >= (plate.size[0] + dx) / 2:
            continue
        x, y = px + offset, py - right_distance
        blocked = []
        for obj in objects:
            ox, oy, _ = obj.pos
            if obj is pudding or abs(x - ox) >= (dx + obj.size[0]) / 2 + gap:
                continue
            clearance = (dy + obj.size[1]) / 2 + gap
            blocked.append((oy + clearance, oy - clearance))
        for upper, lower in sorted(blocked, reverse=True):
            if lower < y < upper:
                y = lower
        spots.append((py - y + 2 * abs(offset), x, y))

    _, x, y = min(spots)
    robot.grasp(pudding)
    robot.place_at(x, y)
