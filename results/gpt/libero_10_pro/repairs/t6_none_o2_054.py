def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    px, py, pz = plate.pos
    table_z = pz - plate.size[2] / 2
    table_right = min(
        o.pos[1] - o.size[1] / 2 for o in objects
        if abs(o.pos[2] - o.size[2] / 2 - table_z) < 0.02
    )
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
    rightmost = py - (plate.size[1] + dy) / 2 - 0.012
    near_y = min(py - 0.11, rightmost)
    target_y = min(near_y, max(py - 0.165, table_right + dy / 2 + 0.005))
    top = pz - plate.size[2] / 2 + dz + 0.02

    candidates = []
    for offset in (0, -0.25, 0.25, -0.5, 0.5):
        x = px + offset * plate.size[0]
        blocked = []
        for obj in objects:
            ox, oy, oz = obj.pos
            sx, sy, sz = obj.size
            if obj is not pudding and oz - sz / 2 < top and abs(x - ox) < (sx + dx) / 2 + 0.012:
                gap = (sy + dy) / 2 + 0.012
                blocked.append((oy - gap, oy + gap))

        positions = [target_y, near_y, rightmost]
        for lo, hi in blocked:
            positions.extend((lo - 0.001, hi + 0.001))
        for y in positions:
            if y <= rightmost and all(y < lo or y > hi for lo, hi in blocked):
                candidates.append((2 * (x - px) ** 2 + (y - target_y) ** 2, x, y))

    _, x, y = min(candidates)
    robot.grasp(pudding)
    robot.place_at(x, y)
