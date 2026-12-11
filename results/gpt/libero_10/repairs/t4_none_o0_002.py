def program(robot):
    plates = sorted(
        (o for o in robot.objects() if o.category == "plate"),
        key=lambda o: o.pos[1],
        reverse=True,
    )

    for name, plate in zip(("white mug", "yellow and white mug"),
                           (plates[0], plates[-1])):
        px, py, pz = plate.pos
        plate_top = pz + plate.size[2] / 2
        tried_place_on = False

        for _ in range(3):
            mug = next(o for o in robot.objects()
                       if o.category == "mug" and o.description == name)
            x, y, z = mug.pos
            if (abs(x - px) < plate.size[0] / 2
                    and abs(y - py) < plate.size[1] / 2
                    and abs(z - mug.size[2] / 2 - plate_top) < 0.01):
                break

            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue

            if tried_place_on:
                robot.place_at(px, py)
            else:
                robot.place_on(plate)
                tried_place_on = True
