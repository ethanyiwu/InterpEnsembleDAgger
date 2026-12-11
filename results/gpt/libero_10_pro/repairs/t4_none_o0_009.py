def program(robot):
    objects = robot.objects()
    plates = sorted(
        (obj for obj in objects if obj.category == "plate"),
        key=lambda obj: obj.pos[1],
    )

    for description, plate in (
        ("white mug", plates[-1]),
        ("yellow and white mug", plates[0]),
    ):
        mug = next(obj for obj in objects
                   if obj.category == "mug" and obj.description == description)
        centered = all(abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 4
                       for i in (0, 1))
        bottom = mug.pos[2] - mug.size[2] / 2 - plate.pos[2]
        half = plate.size[2] / 2
        if centered and -half <= bottom <= half + 0.01:
            continue

        for attempt in range(8):
            try:
                robot.grasp(mug)
                break
            except PrimitiveError:
                if attempt == 7:
                    raise

        robot.place_on(plate)
