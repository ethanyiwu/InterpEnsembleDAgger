def program(robot):
    targets = (("white mug", 1), ("yellow and white mug", -1))
    use_coordinates = set()

    for _ in range(8):
        complete = True
        for name, side in targets:
            objects = robot.objects()
            plate = max(
                (o for o in objects if o.category == "plate"),
                key=lambda o: side * o.pos[1],
            )
            mug = next(o for o in objects if o.category == "mug" and o.description == name)
            bottom = mug.pos[2] - mug.size[2] / 2
            top = plate.pos[2] + plate.size[2] / 2
            centered = all(
                abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 4
                for i in (0, 1)
            )
            if centered and top - plate.size[2] <= bottom < top + 0.015:
                continue

            complete = False
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue

            if name in use_coordinates:
                robot.place_at(plate.pos[0], plate.pos[1])
                use_coordinates.remove(name)
            else:
                robot.place_on(plate)
                use_coordinates.add(name)

        if complete:
            return
