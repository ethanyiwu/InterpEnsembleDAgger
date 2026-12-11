def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    robot.grasp(mug)
    robot.place_on(plate)

    plate_pos = plate.pos
    objects = robot.objects()
    plate = min(
        (o for o in objects if o.category == "plate"),
        key=lambda o: math.dist(o.pos, plate_pos),
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    px, py, pz = plate.pos
    dx, dy, dz = pudding.size
    right = py - max(0.10, (plate.size[1] + dy) / 2 + 0.012)
    top = pz - plate.size[2] / 2 + dz + 0.02

    candidates = []
    xs = {px} | {round(px + f * plate.size[0], 1) for f in (0, -0.25, 0.25, -0.5, 0.5)}
    for x in xs:
        blocked = [
            (oy, (sy + dy) / 2 + 0.012)
            for obj in objects if obj is not pudding
            for (ox, oy, oz), (sx, sy, sz) in [(obj.pos, obj.size)]
            if oz - sz / 2 < top and abs(x - ox) < (sx + dx) / 2 + 0.012
        ]
        row = math.floor(10 * right)
        while any(abs(row / 10 - oy) <= gap for oy, gap in blocked):
            row -= 1
        y = row / 10
        candidates.append((2 * (x - px) ** 2 + (y - right) ** 2, x, y))

    _, x, y = min(candidates)
    robot.grasp(pudding)
    robot.place_at(x, y)
