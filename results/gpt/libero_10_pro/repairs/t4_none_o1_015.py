def program(robot):
    for description, side in (("white mug", max), ("yellow and white mug", min)):
        for _ in range(12):
            objects = robot.objects()
            plate = side((o for o in objects if o.category == "plate"),
                         key=lambda o: o.pos[1])
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == description)
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)
            break
