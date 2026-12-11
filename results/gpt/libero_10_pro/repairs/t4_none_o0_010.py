def program(robot):
    for use_plate in (True, False, True):
        for description, side in (("white mug", -1), ("yellow and white mug", 0)):
            objects = robot.objects()
            plate = sorted(
                (obj for obj in objects if obj.category == "plate"),
                key=lambda obj: obj.pos[1],
            )[side]
            mug = next(obj for obj in objects
                       if obj.category == "mug" and obj.description == description)

            centered = all(abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 4
                           for i in (0, 1))
            bottom = mug.pos[2] - mug.size[2] / 2
            half = plate.size[2] / 2
            if centered and plate.pos[2] - half + 0.002 <= bottom <= plate.pos[2] + half + 0.01:
                continue

            for attempt in range(8):
                try:
                    robot.grasp(mug)
                    break
                except PrimitiveError:
                    if attempt == 7:
                        raise

            if use_plate:
                robot.place_on(plate)
            else:
                robot.place_at(*plate.pos[:2])
