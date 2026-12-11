def program(robot):
    targets = (("white mug", max), ("yellow and white mug", min))

    for _ in range(24):
        complete = True
        for name, side in targets:
            objects = robot.objects()
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)
            plate = side((o for o in objects if o.category == "plate"),
                         key=lambda o: o.pos[1])

            bottom = mug.pos[2] - mug.size[2] / 2
            top = plate.pos[2] + plate.size[2] / 2
            centered = all(abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 2
                           for i in (0, 1))
            if centered and abs(bottom - top) < 0.015:
                continue

            complete = False
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)

        if complete:
            return
