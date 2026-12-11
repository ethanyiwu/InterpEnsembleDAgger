def program(robot):
    targets = (("white mug", max), ("yellow and white mug", min))
    attempts = [0, 0]

    for _ in range(24):
        settled = True
        for i, (name, side) in enumerate(targets):
            objects = robot.objects()
            plate = side((o for o in objects if o.category == "plate"),
                         key=lambda o: o.pos[1])
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)
            x, y, z = plate.pos
            mx, my, mz = mug.pos
            bottom = mz - mug.size[2] / 2
            radius = min(plate.size[:2]) / 4
            if ((mx - x)**2 + (my - y)**2 <= radius**2
                    and z - plate.size[2] / 4 < bottom
                    < z + plate.size[2] / 2 + 0.02):
                attempts[i] = 0
                continue

            settled = False
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            if attempts[i] % 2 == 0:
                robot.place_on(plate)
            else:
                robot.place_at(x, y)
            attempts[i] += 1

        if settled:
            return
