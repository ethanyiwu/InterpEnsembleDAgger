def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    px, py, _ = plate.pos
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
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
    right_limit = py - max(0.12, (plate.size[1] + dy) / 2 + 0.03)
    target_y = min(py - 0.15, right_limit)
    top = pz - plate.size[2] / 2 + dz + 0.02

    candidates = []
    for offset in (0, -0.25, 0.25, -0.5, 0.5):
        x = px + offset * plate.size[0]
        blocked = []
        for obj in objects:
            ox, oy, oz = obj.pos
            sx, sy, sz = obj.size
            if obj is not pudding and oz - sz / 2 < top and abs(x - ox) < (sx + dx) / 2 + 0.02:
                gap = (sy + dy) / 2 + 0.02
                blocked.append((oy - gap, oy + gap))

        positions = [target_y, right_limit]
        for lo, hi in blocked:
            positions.extend((lo - 0.001, hi + 0.001))
        for y in positions:
            if y <= right_limit and all(y < lo or y > hi for lo, hi in blocked):
                candidates.append((2 * (x - px) ** 2 + (y - target_y) ** 2, x, y))

    _, x, y = min(candidates)
    robot.grasp(pudding)
    robot.place_at(x, y)
