def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    plate_pos = plate.pos
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.lower().split() != ["white", "mug"],
    )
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
    gap = (max(plate.size[1], mug.size[1]) + dy) / 2 + 0.02
    distances = {clearance, 0.16, 0.18}
    distances.update(gap + extra for extra in (0, 0.01, 0.025, 0.05, 0.08, 0.12))

    for distance in sorted(distances):
        if distance < clearance:
            continue
        y = py - distance
        for offset in (0, -0.03, 0.03, -0.06, 0.06, -0.09, 0.09):
            if abs(offset) >= (plate.size[0] + dx) / 2:
                continue
            x = px + offset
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
