def program(robot):
    names = ("white mug", "yellow and white mug")
    use_table_placement = set()

    def pairs():
        objects = robot.objects()
        plates = [obj for obj in objects if obj.category == "plate"]
        mugs = {obj.description: obj for obj in objects if obj.category == "mug"}
        left = max(plates, key=lambda obj: obj.pos[1])
        right = min(plates, key=lambda obj: obj.pos[1])
        return ((mugs[names[0]], left), (mugs[names[1]], right))

    def on_plate(mug, plate):
        gap = mug.pos[2] - mug.size[2] / 2 - (plate.pos[2] - plate.size[2] / 2)
        return 0.002 < gap < plate.size[2] + 0.02 and all(
            abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 2 for i in (0, 1)
        )

    for _ in range(14):
        for i in range(2):
            mug, plate = pairs()[i]
            if on_plate(mug, plate):
                continue
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            if i in use_table_placement:
                robot.place_at(plate.pos[0], plate.pos[1])
                use_table_placement.remove(i)
            else:
                robot.place_on(plate)
                use_table_placement.add(i)

        if all(on_plate(mug, plate) for mug, plate in pairs()):
            return

    raise RuntimeError("Could not verify both mug placements")
