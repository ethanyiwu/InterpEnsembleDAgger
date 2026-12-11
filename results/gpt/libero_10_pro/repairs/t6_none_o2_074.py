def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    plate_pos = tuple(plate.pos)
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    px, py, pz = plate.pos
    dx, dy, dz = pudding.size
    clearance = max(0.12, (plate.size[1] + dy) / 2 + 0.025)
    preferred_y = py - max(0.18, clearance)
    top = pz - plate.size[2] / 2 + dz + 0.02

    obstacles = sorted(
        (o for o in objects if o is not pudding and o.pos[2] - o.size[2] / 2 < top),
        key=lambda o: o.pos[1] - o.size[1] / 2,
        reverse=True,
    )
    candidates = []
    for offset in (0, -0.25, 0.25, -0.5, 0.5):
        x = px + offset * plate.size[0]
        for y in (preferred_y, py - clearance):
            for o in obstacles:
                ox, oy, _ = o.pos
                sx, sy, _ = o.size
                gap = (sy + dy) / 2 + 0.012
                if abs(x - ox) < (sx + dx) / 2 + 0.012 and abs(y - oy) < gap:
                    y = oy - gap - 0.001
            candidates.append((2 * (x - px) ** 2 + (y - preferred_y) ** 2, x, y))

    _, x, y = min(candidates)
    robot.grasp(pudding)
    robot.place_at(x, y)
