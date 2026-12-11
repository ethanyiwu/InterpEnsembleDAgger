def program(robot):
    for _ in range(12):
        objects = robot.objects()
        mug = next(o for o in objects if o.category == "mug"
                   and o.description.strip().lower() == "white mug")
        plate = max((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])

        if (mug.pos[2] - mug.size[2] / 2
                > plate.pos[2] - plate.size[2] / 2 + .002
                and all(abs(mug.pos[i] - plate.pos[i]) <= plate.size[i] / 2
                        for i in (0, 1))):
            return

        try:
            robot.grasp(mug)
        except PrimitiveError:
            continue

        robot.place_on(plate)
        return

    raise RuntimeError("Could not grasp the white mug")
