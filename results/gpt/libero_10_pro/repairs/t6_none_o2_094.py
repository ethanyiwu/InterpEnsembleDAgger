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

    tried = set()
    for distance in (0.16, 0.12, 0.26, 0.21, 0.16):
        objects = robot.objects()
        plate = min((o for o in objects if o.category == "plate"),
                    key=lambda o: math.dist(o.pos, plate_pos))
        pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
        px, py, pz = plate.pos
        dx, dy, dz = pudding.size
        width = plate.size[0]
        clearance = (plate.size[1] + dy) / 2
        if (py - pudding.pos[1] >= clearance
                and abs(px - pudding.pos[0]) <= width / 2):
            return

        gap = 0.01
        target_y = py - max(distance, clearance + gap)
        top = pz - plate.size[2] / 2 + dz
        obstacles = sorted(
            (o for o in objects if o is not pudding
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
            if (x, y) not in tried:
                candidates.append((2 * (x - px) ** 2 + (y - target_y) ** 2, x, y))

        if candidates:
            _, x, y = min(candidates)
            tried.add((x, y))
            robot.grasp(pudding)
            robot.place_at(x, y)
