def program(robot):
    pending = [("white mug", max), ("yellow and white mug", min)]

    for _ in range(24):
        for target in pending[:]:
            name, side = target
            objects = robot.objects()
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)
            plate = side((o for o in objects if o.category == "plate"),
                         key=lambda o: o.pos[1])
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)
            pending.remove(target)

        if not pending:
            return
