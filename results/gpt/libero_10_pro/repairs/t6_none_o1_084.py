def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug"
         and "white" in o.description.lower().split()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    plate_pos = tuple(plate.pos)
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    px, py, _ = plate.pos
    dx, dy, _ = pudding.size
    margin = 0.006
    edge = py - (plate.size[1] + dy) / 2 - margin
    target_y = min(edge, py - 0.12)

    spots = []
    for offset in (0, -0.03, 0.03, -0.06, 0.06, -0.09, 0.09):
        if abs(offset) >= (plate.size[0] + dx) / 2:
            continue
        x = px + offset
        blocked = []
        for obj in objects:
            if obj is not pudding and abs(x - obj.pos[0]) < (dx + obj.size[0]) / 2 + margin:
                clearance = (dy + obj.size[1]) / 2 + margin
                blocked.append((obj.pos[1] - clearance, obj.pos[1] + clearance))
        for y in [target_y, edge] + [bound for interval in blocked for bound in interval]:
            if y <= edge and all(not lo < y < hi for lo, hi in blocked):
                spots.append((abs(y - target_y) + 2 * abs(offset), x, y))

    _, x, y = min(spots)
    robot.grasp(pudding)
    robot.place_at(x, y)
