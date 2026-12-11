def program(robot):
    names = ("white mug", "yellow and white mug")

    for _ in range(7):
        objects = robot.objects()
        plates = sorted(
            (obj for obj in objects if obj.category == "plate"),
            key=lambda obj: obj.pos[1],
        )

        for name, plate in zip(names, (plates[-1], plates[0])):
            mug = next(obj for obj in objects
                       if obj.category == "mug" and obj.description == name)
            mug_base = mug.pos[2] - mug.size[2] / 2
            plate_base = plate.pos[2] - plate.size[2] / 2
            if (all(abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 2
                    for i in (0, 1))
                    and 0.002 < mug_base - plate_base < plate.size[2] + 0.02):
                continue

            try:
                robot.grasp(mug)
            except PrimitiveError:
                break
            robot.place_on(plate)
            break
        else:
            return

    raise RuntimeError("Could not verify both mugs on their plates")
