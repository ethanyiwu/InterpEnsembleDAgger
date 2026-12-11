def program(robot):
    for name, side in (("white mug", 1), ("yellow and white mug", -1)):
        for _ in range(6):
            objects = robot.objects()
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)
            plate = max((o for o in objects if o.category == "plate"),
                        key=lambda o: side * o.pos[1])

            bottom = mug.pos[2] - mug.size[2] / 2
            top = plate.pos[2] + plate.size[2] / 2
            if (abs(mug.pos[0] - plate.pos[0]) < plate.size[0] / 4
                    and abs(mug.pos[1] - plate.pos[1]) < plate.size[1] / 4
                    and top - 0.01 <= bottom <= top + 0.015):
                break

            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)
