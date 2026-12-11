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
    gap = 0.012
    nearest_y = py - (plate.size[1] + dy) / 2 - gap
    preferred_y = min(nearest_y, py - 0.18)

    spots = []
    for offset in (0, -0.03, 0.03, -0.06, 0.06, -0.09, 0.09):
        if abs(offset) >= (plate.size[0] + dx) / 2:
            continue
        x = px + offset
        blocked = []
        for obj in objects:
            ox, oy, _ = obj.pos
            sx, sy, _ = obj.size
            if obj is not pudding and abs(x - ox) < (dx + sx) / 2 + gap:
                clearance = (dy + sy) / 2 + gap
                blocked.append((oy + clearance, oy - clearance))
        blocked.sort(reverse=True)
        for start_y in (preferred_y, nearest_y):
            y = start_y
            for hi, lo in blocked:
                if lo < y < hi:
                    y = lo
            spots.append((abs(y - preferred_y) + 2 * abs(offset), x, y))

    _, x, y = min(spots)
    robot.grasp(pudding)
    robot.place_at(x, y)
