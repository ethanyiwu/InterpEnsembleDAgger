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
    right = py - max(0.12, (plate.size[1] + dy) / 2 + 0.012)
    top = pz - plate.size[2] / 2 + dz + 0.02

    candidates = []
    for offset in (0, -0.25, 0.25, -0.5, 0.5):
        x = round(px + offset * plate.size[0], 1)
        blocked = []
        for obj in objects:
            ox, oy, oz = obj.pos
            sx, sy, sz = obj.size
            if obj is not pudding and oz - sz / 2 < top:
                if abs(x - ox) < (sx + dx) / 2 + 0.012:
                    gap = (sy + dy) / 2 + 0.012
                    blocked.append((oy - gap, oy + gap))

        y = math.floor(right * 10) / 10
        for lo, hi in sorted(blocked, key=lambda interval: interval[1], reverse=True):
            if lo <= y <= hi:
                y = math.floor((lo - 0.001) * 10) / 10
        candidates.append((2 * (x - px) ** 2 + (y - right) ** 2, x, y))

    _, x, y = min(candidates)
    robot.grasp(pudding)
    robot.place_at(x, y)
