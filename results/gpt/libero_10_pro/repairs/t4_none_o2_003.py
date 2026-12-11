def program(robot):
    for description, side in (("white mug", -1), ("yellow and white mug", 1)):
        objects = robot.objects()
        mug = next(o for o in objects if o.category == "mug" and o.description == description)
        plate = max((o for o in objects if o.category == "plate"), key=lambda o: side * o.pos[1])
        robot.grasp(mug)
        robot.place_on(plate)
