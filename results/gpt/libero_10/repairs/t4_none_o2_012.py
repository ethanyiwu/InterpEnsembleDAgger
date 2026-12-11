def program(robot):
    objects = robot.objects()
    plates = [obj for obj in objects if obj.category == "plate"]
    left = max(plates, key=lambda obj: obj.pos[1])
    right = min(plates, key=lambda obj: obj.pos[1])
    mugs = {obj.description: obj for obj in objects if obj.category == "mug"}

    for name, plate in (("white mug", left), ("yellow and white mug", right)):
        mug = mugs[name]
        gap = (mug.pos[2] - mug.size[2] / 2) - (plate.pos[2] - plate.size[2] / 2)
        if 0.002 < gap < plate.size[2] + 0.02 and all(
            abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 2 for i in (0, 1)
        ):
            continue
        robot.grasp(mug)
        robot.place_on(plate)
