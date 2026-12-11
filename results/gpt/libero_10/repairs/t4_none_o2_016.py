def program(robot):
    for _ in range(6):
        moved = False
        for name, side in (("white mug", 1), ("yellow and white mug", -1)):
            objects = robot.objects()
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)
            plate = max((o for o in objects if o.category == "plate"),
                        key=lambda o: side * o.pos[1])
            if (abs(mug.pos[0] - plate.pos[0]) < plate.size[0] / 4
                    and abs(mug.pos[1] - plate.pos[1]) < plate.size[1] / 4
                    and mug.pos[2] - mug.size[2] / 2 >= plate.pos[2] - 0.005):
                continue
            moved = True
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)
        if not moved:
            return
