def program(robot):
    for name, side in (("white mug", 1), ("yellow and white mug", -1)):
        for attempt in range(6):
            objects = robot.objects()
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)
            plate = max((o for o in objects if o.category == "plate"),
                        key=lambda o: side * o.pos[1])

            try:
                robot.grasp(mug)
            except PrimitiveError:
                if attempt == 5:
                    raise
                continue

            robot.place_on(plate)
            break
