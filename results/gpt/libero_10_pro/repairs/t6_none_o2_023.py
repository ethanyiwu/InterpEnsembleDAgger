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
    start_y = py - max(0.18, (plate.size[1] + dy) / 2 + 0.03)
    top = pz - plate.size[2] / 2 + dz
    gap = 0.015

    obstacles = []
    for obj in objects:
        if obj is pudding or obj is plate:
            continue
        x, y, z = obj.pos
        sx, sy, sz = obj.size
        if z - sz / 2 < top + gap:
            half_width = (sy + dy) / 2 + gap
            obstacles.append((y + half_width, y - half_width, x, (sx + dx) / 2 + gap))
    obstacles.sort(reverse=True)

    candidates = []
    for fraction in (0, -0.25, 0.25, -0.5, 0.5):
        x = px + fraction * plate.size[0]
        y = start_y
        for upper, lower, ox, clearance in obstacles:
            if abs(x - ox) < clearance and lower < y < upper:
                y = lower
        candidates.append(((x - px) ** 2 + (y - py) ** 2, x, y))

    _, x, y = min(candidates)
    robot.grasp(pudding)
    robot.place_at(x, y)
