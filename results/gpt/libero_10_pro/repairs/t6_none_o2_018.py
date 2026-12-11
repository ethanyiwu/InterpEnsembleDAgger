def program(robot):
    objects = robot.objects()
    plate = next(obj for obj in objects if obj.category == "plate")
    mug = min(
        (obj for obj in objects
         if obj.category == "mug" and "white" in obj.description.lower()),
        key=lambda obj: obj.description.strip().lower() != "white mug",
    )
    px, py, _ = plate.pos
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min(
        (obj for obj in objects if obj.category == "plate"),
        key=lambda obj: (obj.pos[0] - px) ** 2 + (obj.pos[1] - py) ** 2,
    )
    pudding = next(obj for obj in objects
                   if "chocolate pudding" in obj.description.lower())

    x, y, z = plate.pos
    dx, dy, dz = pudding.size
    target_y = y - (plate.size[1] + dy) / 2 - 0.04
    clearance = 0.015
    pudding_top = z - plate.size[2] / 2 + dz

    blocked = []
    for obj in objects:
        if obj is pudding or obj is plate:
            continue
        ox, oy, oz = obj.pos
        sx, sy, sz = obj.size
        if (abs(ox - x) < (sx + dx) / 2 + clearance
                and oz - sz / 2 < pudding_top + clearance):
            half_width = (sy + dy) / 2 + clearance
            blocked.append((oy + half_width, oy - half_width))

    for upper, lower in sorted(blocked, reverse=True):
        if lower < target_y < upper:
            target_y = lower

    robot.grasp(pudding)
    robot.place_at(x, target_y)
