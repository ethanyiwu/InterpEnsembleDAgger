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
    plate = next(o for o in objects if o.category == "plate")
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    px, py, pz = plate.pos
    width, depth, height = plate.size
    dx, dy, dz = pudding.size
    gap = 0.02
    table_z = pz - height / 2
    near_y = py - (depth + dy) / 2 - gap
    right_y = min(near_y, py - 0.18)

    obstacles = sorted(
        (o for o in objects if o is not pudding
         and o.pos[2] - o.size[2] / 2 < table_z + dz + gap),
        key=lambda o: o.pos[1] + o.size[1] / 2,
        reverse=True,
    )
    candidates = []
    for offset in (0, -0.25, 0.25, -0.5, 0.5):
        x = px + offset * width
        for y in (right_y, near_y):
            for o in obstacles:
                ox, oy, _ = o.pos
                sx, sy, _ = o.size
                clearance = (sy + dy) / 2 + gap
                if abs(x - ox) < (sx + dx) / 2 + gap and abs(y - oy) < clearance:
                    y = oy - clearance
            candidates.append((2 * (x - px) ** 2 + (y - right_y) ** 2, x, y))

    _, x, y = min(candidates)
    qx, qy, qz = pudding.pos
    if max(abs(qx - x), abs(qy - y), abs(qz - table_z - dz / 2)) > 0.01:
        robot.grasp(pudding)
        robot.place_at(x, y)
