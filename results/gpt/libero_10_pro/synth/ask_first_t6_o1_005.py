def program(robot):
    objects = robot.objects()
    plate = next(obj for obj in objects if obj.category == "plate")
    mug = min(
        (obj for obj in objects
         if obj.category == "mug" and "white" in obj.description.lower().split()),
        key=lambda obj: obj.description.strip().lower() != "white mug",
    )
    pudding = next(obj for obj in objects
                   if "chocolate pudding" in obj.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    offset = (plate.size[1] + pudding.size[1]) / 2 + 0.015
    robot.grasp(pudding)
    robot.place_at(plate.pos[0], plate.pos[1] + offset)
