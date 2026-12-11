def program(robot):
    for description, side in (("white mug", max), ("yellow and white mug", min)):
        center_directly = False
        for _ in range(12):
            objects = robot.objects()
            plate = side((o for o in objects if o.category == "plate"),
                         key=lambda o: o.pos[1])
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == description)
            mug_bottom = mug.pos[2] - mug.size[2] / 2
            plate_bottom = plate.pos[2] - plate.size[2] / 2
            if (abs(mug.pos[0] - plate.pos[0]) < plate.size[0] / 2
                    and abs(mug.pos[1] - plate.pos[1]) < plate.size[1] / 2
                    and mug_bottom > plate_bottom + 0.001):
                break
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            if center_directly:
                robot.place_at(*plate.pos[:2])
            else:
                robot.place_on(plate)
            center_directly = not center_directly
