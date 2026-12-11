def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug"
         and "white" in o.description.lower().split()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    plate_pos, mug_width = tuple(plate.pos), mug.size[1]
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())
    px, py, _ = plate.pos
    dx, dy, _ = pudding.size

    edge = (plate.size[1] + dy) / 2
    wide_edge = (max(plate.size[1], mug_width) + dy) / 2
    distances = {edge + .006, edge + .012, edge + .015, .13, .14, .16, .18}
    distances.update(wide_edge + gap for gap in (.02, .03, .045, .07, .10, .14))
    candidates = (
        (d, offset) for d in distances if d > edge
        for offset in (0, -.03, .03, -.06, .06, -.09, .09)
        if abs(offset) < (plate.size[0] + dx) / 2
    )
    for d, offset in sorted(candidates, key=lambda pair: pair[0] + 2 * abs(pair[1])):
        x, y = px + offset, py - d
        if all(
            o is pudding
            or abs(x - o.pos[0]) >= (dx + o.size[0]) / 2 + .01
            or abs(y - o.pos[1]) >= (dy + o.size[1]) / 2 + (.005 if o is plate else .01)
            for o in objects
        ):
            robot.grasp(pudding)
            robot.place_at(x, y)
            return
    raise RuntimeError("No clear spot to the right of the plate")
