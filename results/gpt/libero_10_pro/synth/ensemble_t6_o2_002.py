def program(robot):
    objects = robot.objects()
    plate = next(obj for obj in objects if obj.category == "plate")
    mug = next(obj for obj in objects if obj.category == "mug" and "white" in obj.description.lower())
    pudding = next(obj for obj in objects if "chocolate pudding" in obj.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    robot.grasp(pudding)
    offset = (plate.size[1] + pudding.size[1]) / 2 + 0.019
    robot.place_at(round(plate.pos[0] + 0.018, 3), round(plate.pos[1] + offset, 3))
