def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    px, py, pz = plate.pos
    width, depth, height = plate.size
    dx, dy, dz = pudding.size
    gap = 0.02
    clearance = (max(depth, mug.size[1]) + dy) / 2
    distance = max(0.15, clearance + gap)
    qx, qy, _ = pudding.pos

    robot.grasp(mug)
    robot.place_on(plate)
    if clearance <= py - qy <= distance and abs(qx - px) <= width / 2:
        return

    target_y = py - distance
    top = pz - height / 2 + dz
    obstacles = sorted(
        (o for o in objects if o is not pudding and o is not mug
         and o.pos[2] - o.size[2] / 2 < top + gap),
        key=lambda o: o.pos[1] + o.size[1] / 2,
        reverse=True,
    )
    candidates = []
    for offset in (0, -0.25, 0.25, -0.5, 0.5):
        x, y = px + offset * width, target_y
        for o in obstacles:
            ox, oy, _ = o.pos
            sx, sy, _ = o.size
            margin = (sy + dy) / 2 + gap
            if abs(x - ox) < (sx + dx) / 2 + gap and abs(y - oy) < margin:
                y = oy - margin
        candidates.append((2 * (x - px) ** 2 + (y - target_y) ** 2, x, y))

    _, x, y = min(candidates)
    robot.grasp(pudding)
    robot.place_at(x, y)
