def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.lower().split() != ["white", "mug"],
    )
    plate_pos = plate.pos
    mug_width = mug.size[1]
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min(
        (o for o in objects if o.category == "plate"),
        key=lambda o: math.dist(o.pos, plate_pos),
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    px, py, _ = plate.pos
    dx, dy, _ = pudding.size
    clearance = (plate.size[1] + dy) / 2 + 0.015
    gap = (max(plate.size[1], mug_width) + dy) / 2 + 0.02
    preferred = max(0.14, gap)
    distances = {clearance, preferred, 0.16, 0.18}
    distances.update(gap + extra for extra in (0, 0.01, 0.025, 0.05, 0.08, 0.12))
    candidates = (
        (distance, offset)
        for distance in sorted(distances) if distance >= clearance
        for offset in (0, -0.03, 0.03, -0.06, 0.06, -0.09, 0.09)
        if abs(offset) < (plate.size[0] + dx) / 2
    )
    for distance, offset in sorted(
        candidates, key=lambda p: abs(p[0] - preferred) + 2 * abs(p[1])
    ):
        x, y = px + offset, py - distance
        if not any(
            o is not pudding
            and abs(x - o.pos[0]) < (dx + o.size[0]) / 2 + 0.01
            and abs(y - o.pos[1]) < (dy + o.size[1]) / 2 + 0.01
            for o in objects
        ):
            robot.grasp(pudding)
            robot.place_at(x, y)
            return

    raise RuntimeError("No clear spot to the right of the plate")
