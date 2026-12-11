def program(robot):
    objects = robot.objects()
    plates = sorted(
        (o for o in objects if o.category == "plate"),
        key=lambda o: o.pos[1],
    )
    mugs = {o.description: o for o in objects if o.category == "mug"}

    for name, plate in (("white mug", plates[-1]),
                        ("yellow and white mug", plates[0])):
        mug = mugs[name]
        bottom = mug.pos[2] - mug.size[2] / 2
        top = plate.pos[2] + plate.size[2] / 2
        if abs(bottom - top) < 0.015 and all(
            abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 2
            for i in (0, 1)
        ):
            continue

        for _ in range(8):
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)
            break
