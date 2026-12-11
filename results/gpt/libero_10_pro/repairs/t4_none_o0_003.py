def program(robot):
    plates = sorted(
        (obj for obj in robot.objects() if obj.category == "plate"),
        key=lambda obj: obj.pos[1],
    )
    remaining = {"white mug": plates[-1], "yellow and white mug": plates[0]}

    for _ in range(3):
        for description, plate in tuple(remaining.items()):
            mug = next(obj for obj in robot.objects()
                       if obj.category == "mug" and obj.description == description)
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)
            del remaining[description]
        if not remaining:
            break
