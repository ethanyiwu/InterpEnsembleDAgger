def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    plate_pos = plate.pos
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    x, y, _ = plate.pos
    dx, dy, _ = pudding.size
    clearance = (plate.size[1] + dy) / 2
    offsets = [max(0.105, clearance + 0.01)]
    offsets += [clearance + gap for gap in (0.015, 0.02, 0.03, 0.04)]
    offsets += [max(d, clearance + gap) for d, gap in
                ((0.15, 0.015), (0.15, 0.04), (0.16, 0.02), (0.17, 0.02),
                 (0.17, 0.025), (0.18, 0.02), (0.18, 0.025), (0.20, 0.02))]
    offsets += [clearance + gap for gap in
                (0.012, 0.01, 0.007, 0.006, 0.004, 0.003, 0.06, 0.09)]
    obstacles = [o for o in objects if o is not plate and o is not pudding]

    for offset in offsets:
        ty = y - offset
        for tx in (x, x - 0.04, x + 0.04):
            if all(
                abs(o.pos[0] - tx) >= (o.size[0] + dx) / 2 + 0.005
                or abs(o.pos[1] - ty) >= (o.size[1] + dy) / 2 + 0.005
                for o in obstacles
            ):
                robot.grasp(pudding)
                robot.place_at(tx, ty)
                return
