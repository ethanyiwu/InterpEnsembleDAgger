def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    plate_pos, mug_width = tuple(plate.pos), mug.size[1]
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
    gap = (max(plate.size[1], mug_width) + dy) / 2 + 0.02

    for distance in sorted({gap, gap + .025, gap + .05, gap + .08,
                            gap + .12, max(gap, .17), max(gap, .20)}):
        y = py - distance
        for offset in (0, -.03, .03, -.06, .06):
            x = px + offset
            if all(
                abs(x - o.pos[0]) >= (dx + o.size[0]) / 2 + .01
                or abs(y - o.pos[1]) >= (dy + o.size[1]) / 2 + .01
                for o in objects if o is not pudding
            ):
                robot.grasp(pudding)
                robot.place_at(x, y)
                return

    raise RuntimeError("No clear table space to the right of the plate")
