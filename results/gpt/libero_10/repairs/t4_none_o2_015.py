def program(robot):
    for name, side in (("white mug", 1), ("yellow and white mug", -1)):
        for _ in range(6):
            objects = robot.objects()
            mug = next(obj for obj in objects
                       if obj.category == "mug" and obj.description == name)
            plate = max((obj for obj in objects if obj.category == "plate"),
                        key=lambda obj: side * obj.pos[1])
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)
            break
