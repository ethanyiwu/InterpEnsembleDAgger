def program(robot):
    plates = [obj for obj in robot.objects() if obj.category == "plate"]
    left = max(plates, key=lambda plate: plate.pos[1])
    right = min(plates, key=lambda plate: plate.pos[1])

    for description, plate in (("white mug", left), ("yellow and white mug", right)):
        for _ in range(2):
            mug = next(obj for obj in robot.objects()
                       if obj.category == "mug" and obj.description == description)
            x, y, z = mug.pos
            px, py, pz = plate.pos
            if (abs(x - px) < plate.size[0] / 2
                    and abs(y - py) < plate.size[1] / 2
                    and abs(z - mug.size[2] / 2 - pz - plate.size[2] / 2) < 0.012):
                break
            robot.grasp(mug)
            robot.place_on(plate)
