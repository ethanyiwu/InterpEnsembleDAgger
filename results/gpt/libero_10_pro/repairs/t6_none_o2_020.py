def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    px, py, _ = plate.pos
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min(
        (o for o in objects if o.category == "plate"),
        key=lambda o: (o.pos[0] - px) ** 2 + (o.pos[1] - py) ** 2,
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    x, y, z = plate.pos
    dx, dy, dz = pudding.size
    gap = 0.015
    target_y = y - max(0.18, (plate.size[1] + dy) / 2 + gap)
    pudding_top = z - plate.size[2] / 2 + dz

    blocked = []
    for obj in objects:
        if obj is pudding or obj is plate:
            continue
        ox, oy, oz = obj.pos
        sx, sy, sz = obj.size
        if abs(ox - x) < (sx + dx) / 2 + gap and oz - sz / 2 < pudding_top + gap:
            half_width = (sy + dy) / 2 + gap
            blocked.append((oy + half_width, oy - half_width))

    for upper, lower in sorted(blocked, reverse=True):
        if lower < target_y < upper:
            target_y = lower

    robot.grasp(pudding)
    robot.place_at(x, target_y)
