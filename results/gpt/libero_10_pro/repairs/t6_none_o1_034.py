def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    plate_start = tuple(plate.pos)
    mug_width = mug.size[1]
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
    clearance = (max(plate.size[1], mug_width) + dy) / 2
    gap = clearance + .02

    for offset in (0, -.03, .03, -.06, .06, -.09, .09):
        if abs(offset) > x_limit:
            continue
        for distance in dict.fromkeys((max(gap, .18), gap, gap + .025,
                                       gap + .05, gap + .08, gap + .12)):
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
            if tuple(pudding.pos) == before:
                return
            if (clearance <= py - pudding.pos[1] <= distance + .06
                    and abs(pudding.pos[0] - px) <= x_limit):
                return

    raise RuntimeError("Could not place the pudding to the right of the plate")
