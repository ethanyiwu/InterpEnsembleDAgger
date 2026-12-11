def program(robot):
    targets = ("white mug", "yellow and white mug")

    for _ in range(4):
        changed = False
        for index, name in enumerate(targets):
            objects = robot.objects()
            plates = sorted(
                (o for o in objects if o.category == "plate"),
                key=lambda o: o.pos[1],
                reverse=True,
            )
            plate = plates[0 if index == 0 else -1]
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)

            px, py, pz = plate.pos
            dx, dy, dz = plate.size
            x, y, z = mug.pos
            if (abs(x - px) < dx / 2 and abs(y - py) < dy / 2
                    and abs(z - mug.size[2] / 2 - (pz + dz / 2)) < 0.01):
                continue

            changed = True
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)

        if not changed:
            return
