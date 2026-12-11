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
    offset = max(0.18, clearance)
    obstacles = [
        o for o in robot.objects()
        if abs(o.pos[0] - x) < (o.size[0] + dx) / 2
        and o.pos[2] - o.size[2] / 2 < z + dz
    ]
    target_y = next(
        (y - d for d in (offset, offset + 0.04, offset + 0.08, clearance)
         if all(abs(o.pos[1] - (y - d)) >= (o.size[1] + dy) / 2 for o in obstacles)),
        y - offset,
    )

    robot.grasp(pudding)
    robot.place_at(x, target_y)
