def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    x, y, _ = plate.pos
    plate_width = plate.size[1]
    mug_width = mug.size[1]
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    dx, dy, _ = pudding.size
    gap = (max(plate_width, mug_width) + dy) / 2
    for margin in (max(0.015, 0.17 - gap), 0.015, 0.01, 0.006,
                   0.02, 0.03, 0.04, 0.06, 0.09):
        ty = y - gap - margin
        for tx in (x, x - 0.04, x + 0.04):
            if all(
                abs(o.pos[0] - tx) >= (o.size[0] + dx) / 2 + 0.005
                or abs(o.pos[1] - ty) >= (o.size[1] + dy) / 2 + 0.005
                for o in objects if o is not pudding
            ):
                robot.grasp(pudding)
                robot.place_at(tx, ty)
                return
