def program(robot):
    for name, side in (("white mug", 1), ("yellow and white mug", -1)):
        use_coordinates = False
        for _ in range(6):
            objects = robot.objects()
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)
            plate = max((o for o in objects if o.category == "plate"),
                        key=lambda o: side * o.pos[1])
            x, y, z = plate.pos
            if (abs(mug.pos[0] - x) < plate.size[0] / 4
                    and abs(mug.pos[1] - y) < plate.size[1] / 4
                    and mug.pos[2] - mug.size[2] / 2 >= z - 0.005):
                break
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            if use_coordinates:
                robot.place_at(x, y)
            else:
                robot.place_on(plate)
            use_coordinates = not use_coordinates
