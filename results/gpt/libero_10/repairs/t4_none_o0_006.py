def program(robot):
    plates = [obj for obj in robot.objects() if obj.category == "plate"]
    left = max(plates, key=lambda obj: obj.pos[1])
    right = min(plates, key=lambda obj: obj.pos[1])

    for name, plate in (("white mug", left), ("yellow and white mug", right)):
        px, py, pz = plate.pos
        dx, dy, dz = plate.size

        for _ in range(4):
            mug = next(obj for obj in robot.objects()
                       if obj.category == "mug" and obj.description == name)
            x, y, z = mug.pos
            if (abs(x - px) < dx / 2 and abs(y - py) < dy / 2
                    and abs(z - mug.size[2] / 2 - (pz + dz / 2)) < 0.01):
                break

            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue

            robot.place_on(plate)
            break
