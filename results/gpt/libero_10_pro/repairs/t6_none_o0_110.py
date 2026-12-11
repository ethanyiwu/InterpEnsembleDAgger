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

    objects = robot.objects()
    plate = min(
        (o for o in objects if o.category == "plate"),
        key=lambda o: math.dist(o.pos, plate_pos),
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    x, y, _ = plate.pos
    dx, dy, _ = pudding.size
    clearance = (plate.size[1] + dy) / 2

    targets = [(x, y - max(0.095, clearance + 0.005))]
    targets.extend(
        (x + offset, y - max(distance, clearance + gap))
        for distance, gap in (
            (0.105, 0.01), (0.10, 0.005), (0, 0.007), (0, 0.003),
            (0.12, 0.02), (0.15, 0.015), (0.16, 0.02), (0.16, 0.04),
            (0.18, 0.02), (0.20, 0.02), (0, 0.06), (0, 0.09),
        )
        for offset in (0, -0.04, 0.04)
    )

    for tx, ty in targets:
        if all(
            abs(o.pos[0] - tx) >= (o.size[0] + dx) / 2 + 0.005
            or abs(o.pos[1] - ty) >= (o.size[1] + dy) / 2 + 0.005
            for o in objects if o is not plate and o is not pudding
        ):
            robot.grasp(pudding)
            robot.place_at(tx, ty)
            return
