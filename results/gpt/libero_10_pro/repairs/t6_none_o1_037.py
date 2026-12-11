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
    gap = (max(plate.size[1], mug.size[1]) + dy) / 2 + .02
    x_limit = (plate.size[0] + dx) / 2
    blockers = [o for o in objects if o is not pudding and o is not mug]

    robot.grasp(mug)
    robot.place_on(plate)

    distances = (max(gap, .18), gap + .025, gap + .05, gap + .08, gap + .12, gap)
    for offset in (0, -.03, .03, -.06, .06, -.09, .09):
        if abs(offset) > x_limit:
            continue
        for distance in distances:
            x, y = px + offset, py - distance
            if any(
                abs(x - o.pos[0]) < (dx + o.size[0]) / 2 + .01
                and abs(y - o.pos[1]) < (dy + o.size[1]) / 2 + .01
                for o in blockers
            ):
                continue
            robot.grasp(pudding)
            robot.place_at(x, y)
            return

    raise RuntimeError("No clear spot to the right of the plate")
