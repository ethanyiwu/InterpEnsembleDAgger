def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    plate_x, plate_y, _ = plate.pos
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min(
        (o for o in objects if o.category == "plate"),
        key=lambda o: (o.pos[0] - plate_x) ** 2 + (o.pos[1] - plate_y) ** 2,
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    x, y, z = plate.pos
    dx, dy, dz = pudding.size
    target_y = y - (max(plate.size[1], mug.size[1]) + dy) / 2 - 0.02

    blocked = []
    for obj in objects:
        ox, oy, oz = obj.pos
        sx, sy, sz = obj.size
        if obj is not pudding and abs(ox - x) < (sx + dx) / 2 and oz - sz / 2 < z + dz:
            margin = (sy + dy) / 2 + 0.01
            blocked.append((oy + margin, oy - margin))

    for upper, lower in sorted(blocked, reverse=True):
        if lower < target_y < upper:
            target_y = lower

    robot.grasp(pudding)
    robot.place_at(x, target_y)
