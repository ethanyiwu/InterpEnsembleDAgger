def program(robot):
    objects = robot.objects()
    plates = [obj for obj in objects if obj.category == "plate"]
    left = max(plates, key=lambda plate: plate.pos[1])
    right = min(plates, key=lambda plate: plate.pos[1])

    for description, plate in (("white mug", left), ("yellow and white mug", right)):
        mug = next(obj for obj in objects
                   if obj.category == "mug" and obj.description == description)
        x, y, z = mug.pos
        px, py, pz = plate.pos
        mug_bottom = z - mug.size[2] / 2
        plate_top = pz + plate.size[2] / 2
        if (abs(x - px) < plate.size[0] / 2
                and abs(y - py) < plate.size[1] / 2
                and abs(mug_bottom - plate_top) < 0.012):
            continue
        robot.grasp(mug)
        robot.place_on(plate)
