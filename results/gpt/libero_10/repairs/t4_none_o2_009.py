def program(robot):
    names = ("white mug", "yellow and white mug")
    unfinished = set(names)

    for _ in range(7):
        for name, side in zip(names, (-1, 0)):
            if name not in unfinished:
                continue

            objects = robot.objects()
            plates = sorted(
                (obj for obj in objects if obj.category == "plate"),
                key=lambda obj: obj.pos[1],
            )
            plate = plates[side]
            mug = next(obj for obj in objects
                       if obj.category == "mug" and obj.description == name)

            base_gap = (mug.pos[2] - mug.size[2] / 2
                        - plate.pos[2] + plate.size[2] / 2)
            already_placed = (
                0.002 < base_gap < plate.size[2] + 0.02
                and all(abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 2
                        for i in (0, 1))
            )
            if not already_placed:
                try:
                    robot.grasp(mug)
                except PrimitiveError:
                    continue
                robot.place_on(plate)

            unfinished.remove(name)

        if not unfinished:
            return

    raise RuntimeError("Could not grasp " + ", ".join(sorted(unfinished)))
