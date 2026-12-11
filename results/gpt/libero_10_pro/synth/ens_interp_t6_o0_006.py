def program(robot):
    objects = robot.objects()
    plate = next(obj for obj in objects if obj.category == "plate")
    mug = min(
        (obj for obj in objects
         if obj.category == "mug" and "white" in obj.description.lower().split()),
        key=lambda obj: obj.description.lower() != "white mug",
    )
    pudding = next(obj for obj in objects
                   if "chocolate pudding" in obj.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    x, y, _ = plate.pos
    offset = (max(plate.size[1], mug.size[1]) + pudding.size[1]) / 2 + 0.10
    robot.grasp(pudding)
    robot.place_at(x, y - offset)
