def program(robot):
    plates = sorted(
        (obj for obj in robot.objects() if obj.category == "plate"),
        key=lambda obj: obj.pos[1],
        reverse=True,
    )
    targets = tuple(zip(("white mug", "yellow and white mug"), plates))

    for place_at_center in (False, True, False):
        for description, plate in targets:
            mug = next(obj for obj in robot.objects()
                       if obj.category == "mug" and obj.description == description)
            x, y, z = mug.pos
            px, py, pz = plate.pos
            dx, dy, dz = plate.size
            if (abs(x - px) < dx / 2 and abs(y - py) < dy / 2
                    and z - mug.size[2] / 2 >= pz - dz / 2 - 0.005):
                continue
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            if place_at_center:
                robot.place_at(px, py)
            else:
                robot.place_on(plate)
