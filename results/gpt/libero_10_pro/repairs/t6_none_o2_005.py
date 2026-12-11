def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    x, y, z = plate.pos
    dx, dy, dz = pudding.size
    clearance = (max(plate.size[1], mug.size[1]) + dy) / 2 + 0.01
    target_y = y - clearance
    for obj in objects:
        if obj is plate or obj is mug or obj is pudding:
            continue
        ox, oy, oz = obj.pos
        sx, sy, sz = obj.size
        if (abs(ox - x) < (sx + dx) / 2
                and abs(oy - target_y) < (sy + dy) / 2
                and oz - sz / 2 < z + dz):
            target_y = y - max(0.18, clearance)
            break

    robot.grasp(pudding)
    robot.place_at(x, target_y)
