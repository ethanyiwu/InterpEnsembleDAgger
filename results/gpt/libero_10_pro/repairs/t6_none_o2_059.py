def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min(
        (o for o in objects if o.category == "plate"),
        key=lambda o: math.dist(o.pos, plate.pos),
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    px, py, pz = plate.pos
    dx, dy, dz = pudding.size
    clearance = max(0.10, (plate.size[1] + dy) / 2 + 0.012)
    right = py - max(0.18, clearance)
    limit = math.floor(10 * (py - clearance))
    top = pz - plate.size[2] / 2 + dz + 0.02

    candidates = []
    xs = {px} | {round(px + f * plate.size[0], 1) for f in (0, -0.25, 0.25, -0.5, 0.5)}
    for x in xs:
        blocked = []
        rows = {min(limit, round(10 * right))}
        for obj in objects:
            ox, oy, oz = obj.pos
            sx, sy, sz = obj.size
            if obj is pudding or oz - sz / 2 >= top:
                continue
            if abs(x - ox) < (sx + dx) / 2 + 0.012:
                gap = (sy + dy) / 2 + 0.012
                lo, hi = oy - gap, oy + gap
                blocked.append((lo, hi))
                rows.update((math.ceil(10 * lo) - 1, math.floor(10 * hi) + 1))

        for row in rows:
            y = row / 10
            if row <= limit and all(not lo <= y <= hi for lo, hi in blocked):
                candidates.append((2 * (x - px) ** 2 + (y - right) ** 2, x, y))

    _, x, y = min(candidates)
    robot.grasp(pudding)
    robot.place_at(x, y)
