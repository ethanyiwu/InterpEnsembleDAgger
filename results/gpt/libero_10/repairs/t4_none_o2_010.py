def program(robot):
    names = ("white mug", "yellow and white mug")

    def inspect():
        objects = robot.objects()
        plates = sorted(
            (obj for obj in objects if obj.category == "plate"),
            key=lambda obj: obj.pos[1],
        )
        mugs = {obj.description: obj for obj in objects if obj.category == "mug"}
        return [(mugs[names[0]], plates[-1]), (mugs[names[1]], plates[0])]

    def on_plate(mug, plate):
        base_gap = mug.pos[2] - mug.size[2] / 2 - (
            plate.pos[2] - plate.size[2] / 2
        )
        return (
            0.002 < base_gap < plate.size[2] + 0.02
            and all(abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 2
                    for i in (0, 1))
        )

    for _ in range(7):
        for i in range(2):
            mug, plate = inspect()[i]
            if on_plate(mug, plate):
                continue
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)

        if all(on_plate(mug, plate) for mug, plate in inspect()):
            return

    raise RuntimeError("Could not verify both mug placements")
