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
    nearest_y = py - (plate.size[1] + dy) / 2 - 0.03
    target_y = min(nearest_y, py - 0.18)
    top = pz - plate.size[2] / 2 + dz + 0.02

    candidates = []
    for offset in (0, -0.25, 0.25, -0.5, 0.5):
        x = px + offset * plate.size[0]
        blocked = []
        for o in objects:
            ox, oy, oz = o.pos
            sx, sy, sz = o.size
            if o is not pudding and oz - sz / 2 < top and abs(x - ox) < (sx + dx) / 2 + 0.02:
                clearance = (sy + dy) / 2 + 0.02
                blocked.append((oy + clearance, oy - clearance))
        blocked.sort(reverse=True)
        for y in (target_y, nearest_y):
            for upper, lower in blocked:
                if lower <= y <= upper:
                    y = lower - 0.001
            candidates.append((2 * (x - px) ** 2 + (y - target_y) ** 2, x, y))

    _, x, y = min(candidates)
    robot.grasp(pudding)
    robot.place_at(x, y)
