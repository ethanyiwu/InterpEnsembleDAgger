def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    px, py, _ = plate.pos
    dx, dy, _ = pudding.size
    gap = (max(plate.size[1], mug.size[1]) + dy) / 2 + 0.02
    blockers = [o for o in objects if o is not mug and o is not pudding]

    robot.grasp(mug)
    robot.place_on(plate)

    for offset in (0, -0.03, 0.03, -0.06, 0.06, -0.09, 0.09):
        if abs(offset) > (plate.size[0] + dx) / 2:
            continue
        for distance in (gap, gap + 0.025, gap + 0.05, gap + 0.08, max(gap, 0.18), gap + 0.12):
            x, y = px + offset, py - distance
            if any(
                abs(x - o.pos[0]) < (dx + o.size[0]) / 2 + 0.01
                and abs(y - o.pos[1]) < (dy + o.size[1]) / 2 + 0.01
                for o in blockers
            ):
                continue
            robot.grasp(pudding)
            robot.place_at(x, y)
            return

    raise RuntimeError("No clear spot to the right of the plate")
