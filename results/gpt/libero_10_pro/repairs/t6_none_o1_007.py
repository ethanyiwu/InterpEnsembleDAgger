def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    plate_pos = plate.pos
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min(
        (o for o in objects if o.category == "plate"),
        key=lambda o: sum((a - b) ** 2 for a, b in zip(o.pos, plate_pos)),
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    x, y, _ = plate.pos
    px, py, _ = pudding.size
    gap = max(0.10, (max(plate.size[1], mug.size[1]) + py) / 2 + 0.02)

    for distance in sorted({gap, gap + 0.025, gap + 0.05, gap + 0.08, gap + 0.12, 0.18}):
        if distance < gap:
            continue
        ty = y - distance
        for dx in (0, -0.03, 0.03, -0.06, 0.06):
            tx = x + dx
            if all(
                abs(o.pos[0] - tx) >= (o.size[0] + px) / 2 + 0.01
                or abs(o.pos[1] - ty) >= (o.size[1] + py) / 2 + 0.01
                for o in objects if o is not pudding
            ):
                robot.grasp(pudding)
                robot.place_at(tx, ty)
                return
