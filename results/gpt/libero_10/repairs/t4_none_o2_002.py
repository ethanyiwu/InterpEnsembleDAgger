def program(robot):
    names = ("white mug", "yellow and white mug")

    for _ in range(3):
        objects = robot.objects()
        plates = sorted(
            (obj for obj in objects if obj.category == "plate"),
            key=lambda obj: obj.pos[1],
        )
        moved = False
        for name, plate in zip(names, (plates[-1], plates[0])):
            mug = next(
                obj for obj in robot.objects()
                if obj.category == "mug" and obj.description == name
            )
            x, y, z = mug.pos
            px, py, pz = plate.pos
            bottom = z - mug.size[2] / 2
            top = pz + plate.size[2] / 2
            if math.hypot(x - px, y - py) <= 0.04 and abs(bottom - top) <= 0.015:
                continue
            robot.grasp(mug)
            robot.place_on(plate)
            moved = True
        if not moved:
            return
