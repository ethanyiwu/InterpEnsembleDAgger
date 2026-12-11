def program(robot):
    for name, side in (("white mug", -1), ("yellow and white mug", 1)):
        for attempt in range(16):
            objects = robot.objects()
            plate = max(
                (obj for obj in objects if obj.category == "plate"),
                key=lambda obj: side * obj.pos[1],
            )
            mug = next(
                obj for obj in objects
                if obj.category == "mug" and obj.description == name
            )
            height = mug.pos[2] - mug.size[2] / 2 - plate.pos[2]
            half_thickness = plate.size[2] / 2
            centered = all(
                abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 4
                for i in (0, 1)
            )
            if centered and 0.002 - half_thickness <= height < half_thickness + 0.015:
                break

            try:
                robot.grasp(mug)
            except PrimitiveError:
                if attempt == 15:
                    raise
                continue

            robot.place_on(plate)
            break
