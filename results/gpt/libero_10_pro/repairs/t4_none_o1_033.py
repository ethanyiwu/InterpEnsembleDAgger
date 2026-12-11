def program(robot):
    targets = (("white mug", max), ("yellow and white mug", min))
    try_at = set()

    for _ in range(24):
        done = True
        for name, side in targets:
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
                continue

            done = False
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue

            if name in try_at:
                robot.place_at(x, y)
                try_at.remove(name)
            else:
                robot.place_on(plate)
                try_at.add(name)

        if done:
            return
