def program(robot):
    for attempt in range(3):
        objects = robot.objects()
        mug = next(o for o in objects if o.category == "mug"
                   and o.description.strip().lower() == "white mug")
        plate = max((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])

        mug_bottom = mug.pos[2] - mug.size[2] / 2
        plate_bottom = plate.pos[2] - plate.size[2] / 2
        if (mug_bottom > plate_bottom + 0.002
                and all(abs(mug.pos[i] - plate.pos[i]) <= plate.size[i] / 2
                        for i in (0, 1))):
            return

        robot.grasp(mug)
        if attempt < 2:
            robot.place_on(plate)
        else:
            robot.place_at(plate.pos[0], plate.pos[1])
