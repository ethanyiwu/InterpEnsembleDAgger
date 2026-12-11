def program(robot):
    for description, select in (("white mug", max), ("yellow and white mug", min)):
        use_coordinates = False
        for _ in range(12):
            objects = robot.objects()
            plate = select((o for o in objects if o.category == "plate"),
                           key=lambda o: o.pos[1])
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == description)

            x, y, z = plate.pos
            dx, dy, dz = (a - b for a, b in zip(mug.pos, plate.pos))
            base = dz - (mug.size[2] - plate.size[2]) / 2
            if (dx**2 + dy**2 < (min(plate.size[:2]) / 4)**2
                    and -0.002 <= base <= plate.size[2] + 0.012):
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
