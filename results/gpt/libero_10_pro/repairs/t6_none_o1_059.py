def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug"
         and "white" in o.description.lower().split()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    plate_pos, mug_width = plate.pos, mug.size[1]
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    px, py, _ = plate.pos
    dx, dy, _ = pudding.size

    edge = (plate.size[1] + dy) / 2
    clearance = (max(plate.size[1], mug_width) + dy) / 2 + 0.02
    preferred = max(0.16, clearance)
    distances = {preferred, edge + 0.012, edge + 0.015,
                 max(0.13, clearance), 0.14, 0.16, 0.18}
    distances.update(clearance + gap for gap in (0, 0.01, 0.025, 0.05, 0.08, 0.12))
    candidates = (
        (d, offset) for d in distances if d > edge
        for offset in (0, -0.03, 0.03, -0.06, 0.06, -0.09, 0.09)
        if abs(offset) < (plate.size[0] + dx) / 2
    )
    for d, offset in sorted(candidates, key=lambda p: abs(p[0] - preferred) + 2 * abs(p[1])):
        x, y = px + offset, py - d
        if all(
            o is pudding
            or abs(x - o.pos[0]) >= (dx + o.size[0]) / 2 + 0.01
            or abs(y - o.pos[1]) >= (dy + o.size[1]) / 2 + 0.01
            for o in objects
        ):
            robot.grasp(pudding)
            robot.place_at(x, y)
            return
    raise RuntimeError("No clear spot to the right of the plate")
