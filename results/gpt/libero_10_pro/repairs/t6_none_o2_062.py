def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    plate_pos = plate.pos
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min(
        (o for o in objects if o.category == "plate"),
        key=lambda o: math.dist(o.pos, plate_pos),
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    px, py, pz = plate.pos
    dx, dy, dz = pudding.size
    right = py - max(0.18, (plate.size[1] + dy) / 2 + 0.03)
    top = pz - plate.size[2] / 2 + dz + 0.02

    candidates = []
    for fraction in (0, -0.25, 0.25, -0.5, 0.5):
        x = px + fraction * plate.size[0]
        blocked = []
        for obj in objects:
            if obj is pudding:
                continue
            ox, oy, oz = obj.pos
            sx, sy, sz = obj.size
            if oz - sz / 2 < top and abs(x - ox) < (sx + dx) / 2 + 0.012:
                blocked.append((oy, (sy + dy) / 2 + 0.012))

        y = right
        while any(abs(y - oy) < gap for oy, gap in blocked):
            y -= 0.025
        candidates.append((2 * (x - px) ** 2 + (y - right) ** 2, x, y))

    _, x, y = min(candidates)
    robot.grasp(pudding)
    robot.place_at(x, y)
