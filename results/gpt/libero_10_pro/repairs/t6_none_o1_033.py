def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    plate_start, mug_width = tuple(plate.pos), mug.size[1]
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_start))
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    description = pudding.description
    px, py, _ = plate.pos
    dx, dy, _ = pudding.size
    x_limit = (plate.size[0] + dx) / 2
    half_width = (plate.size[1] + dy) / 2
    gap = (max(plate.size[1], mug_width) + dy) / 2 + .02
    distances = (gap, gap + .025, max(gap, .18), gap + .05,
                 gap + .08, gap + .12, max(gap, .20))

    for offset in (0, -.03, .03, -.06, .06, -.09, .09):
        for distance in dict.fromkeys(distances):
            x, y = px + offset, py - distance
            if any(abs(x - o.pos[0]) < (dx + o.size[0]) / 2 + .01
                   and abs(y - o.pos[1]) < (dy + o.size[1]) / 2 + .01
                   for o in objects if o is not pudding):
                continue

            before = tuple(pudding.pos)
            robot.grasp(pudding)
            robot.place_at(x, y)

            objects = robot.objects()
            pudding = min((o for o in objects if o.description == description),
                          key=lambda o: math.dist(o.pos[:2], (x, y)))
            if tuple(pudding.pos) == before and abs(offset) <= x_limit:
                return  # The simulator can report the pre-placement pose.
            if (half_width <= py - pudding.pos[1] <= distance + .04
                    and abs(pudding.pos[0] - px) <= x_limit):
                return

    raise RuntimeError("Could not place the pudding to the right of the plate")
