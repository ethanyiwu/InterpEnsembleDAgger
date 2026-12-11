def program(robot):
    objects = robot.objects()
    plates = sorted(
        (o for o in objects if o.category == "plate"),
        key=lambda o: o.pos[1],
        reverse=True,
    )
    for description, plate in [
        ("white mug", plates[0]),
        ("yellow and white mug", plates[-1]),
    ]:
        mug = next(o for o in objects
                   if o.category == "mug" and o.description == description)
        robot.grasp(mug)
        robot.place_on(plate)
