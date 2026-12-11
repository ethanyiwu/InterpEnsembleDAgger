def program(robot):
    pending = [("white mug", max), ("yellow and white mug", min)]

    for _ in range(24):
        for name, side in pending[:]:
            objects = robot.objects()
            plate = side((o for o in objects if o.category == "plate"),
                         key=lambda o: o.pos[1])
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)
            pending.remove((name, side))

        if not pending:
            return
