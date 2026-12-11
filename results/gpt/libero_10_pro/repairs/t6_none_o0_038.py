def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    obstacles = [o for o in objects if o is not pudding]
    x, y, _ = plate.pos
    dx, dy, _ = pudding.size
    gap = (max(plate.size[1], mug.size[1]) + dy) / 2
    offsets = (gap + 0.015, gap + 0.01, gap + 0.03, gap + 0.005,
               max(0.15, gap + 0.04), max(0.18, gap + 0.04))

    for target_x in (x, x - 0.04, x + 0.04):
        for offset in offsets:
            target_y = y - offset
            if all(
                abs(o.pos[0] - target_x) >= (o.size[0] + dx) / 2 + 0.005
                or abs(o.pos[1] - target_y) >= (o.size[1] + dy) / 2 + 0.005
                for o in obstacles
            ):
                robot.grasp(pudding)
                robot.place_at(target_x, target_y)
                return
