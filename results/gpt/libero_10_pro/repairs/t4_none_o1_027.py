def program(robot):
    targets = (("white mug", max), ("yellow and white mug", min))
    use_coordinates = set()
    for _ in range(24):
        complete = True
        for name, side in targets:
            objects = robot.objects()
            plate = side((o for o in objects if o.category == "plate"),
                         key=lambda o: o.pos[1])
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)
            x, y, z = plate.pos
            mx, my, mz = mug.pos
            bottom = mz - mug.size[2] / 2
            if ((mx - x)**2 + (my - y)**2 <= (min(plate.size[:2]) / 4)**2
                    and z - plate.size[2] / 4 < bottom
                    < z + plate.size[2] / 2 + 0.02):
                continue

            complete = False
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue

            if name in use_coordinates:
                robot.place_at(x, y)
                use_coordinates.remove(name)
            else:
                robot.place_on(plate)
                use_coordinates.add(name)

        if complete:
            return
