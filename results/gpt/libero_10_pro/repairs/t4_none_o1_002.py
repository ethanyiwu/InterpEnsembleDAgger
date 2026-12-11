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
        mug = next(
            obj for obj in objects
            if obj.category == "mug" and obj.description == description
        )
        robot.grasp(mug)
        robot.place_on(plate)
