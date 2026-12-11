def program(robot):
    plates = sorted(
        (obj for obj in robot.objects() if obj.category == "plate"),
        key=lambda obj: obj.pos[1],
    )
    targets = (("white mug", plates[-1]), ("yellow and white mug", plates[0]))

    for _ in range(4):
        settled = 0
        for description, plate in targets:
            mug = next(obj for obj in robot.objects()
                       if obj.category == "mug" and obj.description == description)
            centered = all(abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 4
                           for i in (0, 1))
            bottom = mug.pos[2] - mug.size[2] / 2
            if centered and abs(bottom - plate.pos[2]) <= plate.size[2] / 2:
                settled += 1
                continue
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)
        if settled == len(targets):
            break
