def program(robot):
    plates = sorted(
        (obj for obj in robot.objects() if obj.category == "plate"),
        key=lambda obj: obj.pos[1],
    )
    targets = (("white mug", plates[-1]), ("yellow and white mug", plates[0]))

    for use_center in (False, True) * 4:
        settled = 0
        for description, plate in targets:
            mug = next(obj for obj in robot.objects()
                       if obj.category == "mug" and obj.description == description)
            centered = all(abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 4
                           for i in (0, 1))
            height = mug.pos[2] - mug.size[2] / 2 - plate.pos[2]
            half_thickness = plate.size[2] / 2
            if centered and -half_thickness <= height <= half_thickness + 0.01:
                settled += 1
                continue

            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            if use_center:
                robot.place_at(plate.pos[0], plate.pos[1])
            else:
                robot.place_on(plate)

        if settled == len(targets):
            return
