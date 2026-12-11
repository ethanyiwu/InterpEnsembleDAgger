def program(robot):
    plates = sorted(
        (obj for obj in robot.objects() if obj.category == "plate"),
        key=lambda obj: obj.pos[1],
    )
    for name, plate in zip(
        ("white mug", "yellow and white mug"), (plates[-1], plates[0])
    ):
        px, py, pz = plate.pos
        top = pz + plate.size[2] / 2
        for use_coordinates in (False, True) * 3:
            mug = next(
                obj for obj in robot.objects()
                if obj.category == "mug" and obj.description == name
            )
            x, y, z = mug.pos
            bottom = z - mug.size[2] / 2
            if math.hypot(x - px, y - py) <= 0.04 and abs(bottom - top) <= 0.015:
                break
            robot.grasp(mug)
            if use_coordinates:
                robot.place_at(px, py)
            else:
                robot.place_on(plate)
