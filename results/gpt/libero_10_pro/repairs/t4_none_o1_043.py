def program(robot):
    for _ in range(8):
        complete = True
        for name, side in (("white mug", 1), ("yellow and white mug", -1)):
            objects = robot.objects()
            plate = max(
                (o for o in objects if o.category == "plate"),
                key=lambda o: side * o.pos[1],
            )
            mug = next(o for o in objects if o.category == "mug" and o.description == name)
            bottom = mug.pos[2] - mug.size[2] / 2
            plate_base = plate.pos[2] - plate.size[2] / 2
            plate_top = plate.pos[2] + plate.size[2] / 2
            centered = all(
                abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 4
                for i in (0, 1)
            )
            if centered and plate_base + 0.002 <= bottom < plate_top + 0.015:
                continue

            complete = False
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)

        if complete:
            return
