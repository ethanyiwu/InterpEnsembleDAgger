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
    near = py - (max(depth, mug.size[1]) + dy) / 2 - gap
    preferred = near - 0.04
    obstacles = sorted(
        (o for o in objects if o is not pudding
         and o.pos[2] - o.size[2] / 2 < pz - height / 2 + dz + gap),
        key=lambda o: o.pos[1] + o.size[1] / 2,
        reverse=True,
    )

    candidates = []
    for offset in (0, -0.25, 0.25, -0.5, 0.5):
        x = px + offset * width
        for y in (preferred, near):
            for o in obstacles:
                ox, oy, _ = o.pos
                sx, sy, _ = o.size
                margin = (sy + dy) / 2 + gap
                if abs(x - ox) < (sx + dx) / 2 + gap and abs(y - oy) < margin:
                    y = oy - margin
            candidates.append((2 * (x - px) ** 2 + (y - preferred) ** 2, x, y))

    _, x, y = min(candidates)
    qx, qy, _ = pudding.pos
    if abs(qx - x) > 0.01 or abs(qy - y) > 0.01:
        robot.grasp(pudding)
        robot.place_at(x, y)
