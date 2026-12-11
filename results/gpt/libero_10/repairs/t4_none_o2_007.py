def program(robot):
    plates = sorted(
        (obj for obj in robot.objects() if obj.category == "plate"),
        key=lambda obj: obj.pos[1],
    )

    for name, plate in (("white mug", plates[-1]),
                        ("yellow and white mug", plates[0])):
        for attempt in range(6):
            mug = next(obj for obj in robot.objects()
                       if obj.category == "mug" and obj.description == name)
            try:
                robot.grasp(mug)
                break
            except PrimitiveError:
                if attempt == 5:
                    raise

        robot.place_on(plate)
