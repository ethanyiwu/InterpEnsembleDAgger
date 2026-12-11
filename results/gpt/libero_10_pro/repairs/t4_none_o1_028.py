def program(robot):
    pending = {"white mug": max, "yellow and white mug": min}

    for _ in range(24):
        for name, side in tuple(pending.items()):
            objects = robot.objects()
            plate = side((o for o in objects if o.category == "plate"),
                         key=lambda o: o.pos[1])
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)

            x, y, z = plate.pos
            mx, my, mz = mug.pos
            bottom = mz - mug.size[2] / 2
            on_plate = (
                (mx - x)**2 + (my - y)**2 <= (min(plate.size[:2]) / 4)**2
                and z - plate.size[2] / 4 < bottom < z + plate.size[2] / 2 + 0.02
            )
            if not on_plate:
                try:
                    robot.grasp(mug)
                except PrimitiveError:
                    continue
                robot.place_on(plate)

            del pending[name]

        if not pending:
            return
