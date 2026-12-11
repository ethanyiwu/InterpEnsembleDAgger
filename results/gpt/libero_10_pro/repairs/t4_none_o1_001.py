def program(robot):
    objects = robot.objects()
    plates = sorted(
        (o for o in objects if o.category == "plate"),
        key=lambda o: o.pos[1],
        reverse=True,
    )

    for description, plate in zip(
        ("white mug", "yellow and white mug"), (plates[0], plates[-1])
    ):
        mug = next(o for o in objects if o.category == "mug" and o.description == description)
        robot.grasp(mug)
        robot.place_on(plate)

        mug = next(o for o in robot.objects() if o.category == "mug" and o.description == description)
        if any(abs(mug.pos[i] - plate.pos[i]) > plate.size[i] / 2 for i in (0, 1)):
            robot.grasp(mug)
            robot.place_at(*plate.pos[:2])
