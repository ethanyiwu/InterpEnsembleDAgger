def program(robot):
    objects = robot.objects()
    plate = next(obj for obj in objects if obj.category == "plate")
    mug = min(
        (obj for obj in objects
         if obj.category == "mug" and "white" in obj.description.lower()),
        key=lambda obj: obj.description.lower() != "white mug",
    )
    pudding = next(obj for obj in objects if "chocolate pudding" in obj.description.lower())

    x, y, _ = plate.pos
    clearance = (plate.size[1] + pudding.size[1]) / 2 + 0.015

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(x, y + clearance)
