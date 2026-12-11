def program(robot):
    offsets = ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))
    for name, side in (("white mug", max), ("yellow and white mug", min)):
        attempt = 0
        for _ in range(24):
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
                break

            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue

            if attempt % 2 == 0:
                robot.place_on(plate)
            else:
                dx, dy = offsets[(attempt // 2) % len(offsets)]
                robot.place_at(x + dx * radius / 2, y + dy * radius / 2)
            attempt += 1
