def program(robot):
    for _ in range(12):
        complete = True
        for description, side in (("white mug", max), ("yellow and white mug", min)):
            objects = robot.objects()
            plate = side((o for o in objects if o.category == "plate"),
                         key=lambda o: o.pos[1])
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == description)

            bottom = mug.pos[2] - mug.size[2] / 2
            half_height = plate.size[2] / 2
            if (plate.pos[2] - half_height / 2 < bottom
                    <= plate.pos[2] + half_height + 0.01
                    and all(abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 2
                            for i in (0, 1))):
                continue

            complete = False
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)

        if complete:
            return
