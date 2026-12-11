def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    plate_pos = tuple(plate.pos)
    mug_width = mug.size[1]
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
    gap = (max(plate.size[1], mug_width) + dy) / 2 + 0.02

    distances = (gap, max(gap, 0.14), max(gap, 0.12), gap + 0.025,
                 gap + 0.05, max(gap, 0.17), max(gap, 0.18), gap + 0.08, gap + 0.12)
    for distance in distances:
        for offset in (0, -0.03, 0.03, -0.06, 0.06):
            tx, ty = x + offset, y - distance
            if all(
                abs(o.pos[0] - tx) >= (o.size[0] + dx) / 2 + 0.01
                or abs(o.pos[1] - ty) >= (o.size[1] + dy) / 2 + 0.01
                for o in objects if o is not pudding
            ):
                robot.grasp(pudding)
                robot.place_at(tx, ty)
                return

    raise RuntimeError("No clear placement to the right of the plate")
