def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    px, py, _ = plate.pos
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min(
        (o for o in objects if o.category == "plate"),
        key=lambda o: (o.pos[0] - px) ** 2 + (o.pos[1] - py) ** 2,
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    px, py, pz = plate.pos
    dx, dy, dz = pudding.size
    gap = 0.01
    target_y = py - max(0.16, (plate.size[1] + dy) / 2 + gap)
    top = pz - plate.size[2] / 2 + dz + gap

    obstacles = []
    for obj in objects:
        ox, oy, oz = obj.pos
        sx, sy, sz = obj.size
        if obj is not plate and obj is not pudding and oz - sz / 2 < top:
            margin = (sy + dy) / 2 + gap
            obstacles.append((oy + margin, oy - margin, ox, (sx + dx) / 2 + gap))
    obstacles.sort(reverse=True)

    candidates = []
    for offset in (0, -0.25, 0.25, -0.5, 0.5):
        x, y = px + offset * plate.size[0], target_y
        for upper, lower, ox, margin in obstacles:
            if abs(x - ox) < margin and lower < y < upper:
                y = lower
        candidates.append(((x - px) ** 2 + (y - target_y) ** 2, x, y))

    _, x, y = min(candidates)
    robot.grasp(pudding)
    robot.place_at(x, y)
