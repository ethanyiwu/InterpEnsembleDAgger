def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)

    x, y, _ = plate.pos
    clearance = (max(plate.size[1], mug.size[1]) + pudding.size[1]) / 2 + 0.015
    robot.place_at(round(x * 20) / 20, math.ceil((y + clearance) * 20) / 20)
