def program(robot):
    for description, side in (("white mug", max), ("yellow and white mug", min)):
        for _ in range(12):
            objects = robot.objects()
            plate = side((o for o in objects if o.category == "plate"),
                         key=lambda o: o.pos[1])
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == description)

            mug_bottom = mug.pos[2] - mug.size[2] / 2
            plate_bottom = plate.pos[2] - plate.size[2] / 2
            if (mug_bottom > plate_bottom + 0.001
                    and all(abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 2
                            for i in (0, 1))):
                break

            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)
            break
