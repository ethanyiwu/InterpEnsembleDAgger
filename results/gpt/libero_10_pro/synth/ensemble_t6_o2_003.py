def program(robot):
    import math

    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    x = round(round(plate.pos[0] * 20) / 20, 2)
    y = math.ceil((plate.pos[1] + (plate.size[1] + pudding.size[1]) / 2) * 20) / 20

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(x, y)
