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

    x, y, _ = plate.pos
    dx, dy, _ = pudding.size
    gap = (max(plate.size[1], mug.size[1]) + dy) / 2 + 0.005
    obstacles = [o for o in objects if o is not plate and o is not mug and o is not pudding]

    target_y = y - gap
    for offset in (max(0.17, gap + 0.035), gap + 0.005, gap + 0.025):
        candidate_y = y - offset
        if all(
            abs(o.pos[0] - x) >= (o.size[0] + dx) / 2 + 0.01
            or abs(o.pos[1] - candidate_y) >= (o.size[1] + dy) / 2 + 0.01
            for o in obstacles
        ):
            target_y = candidate_y
            break

    robot.grasp(pudding)
    robot.place_at(x, target_y)
