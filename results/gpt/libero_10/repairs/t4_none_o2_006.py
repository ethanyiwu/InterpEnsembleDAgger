def program(robot):
    plates = [obj for obj in robot.objects() if obj.category == "plate"]
    left = max(plates, key=lambda obj: obj.pos[1])
    right = min(plates, key=lambda obj: obj.pos[1])

    for name, plate in (("white mug", left), ("yellow and white mug", right)):
        def find_mug():
            return next(obj for obj in robot.objects()
                        if obj.category == "mug" and obj.description == name)

        px, py, pz = plate.pos
        dx, dy, dz = plate.size
        for attempt in range(6):
            try:
                robot.grasp(find_mug())
            except PrimitiveError:
                continue

            if attempt % 2 == 0:
                robot.place_on(plate)
            else:
                robot.place_at(px, py)

            mug = find_mug()
            x, y, z = mug.pos
            if (abs(x - px) <= dx / 2 and abs(y - py) <= dy / 2
                    and z - mug.size[2] / 2 >= pz - dz / 4):
                break
