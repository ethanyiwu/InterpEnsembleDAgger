def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects if o.category == "mug" and "white" in o.description.lower())
    plate = next(o for o in objects if o.category == "plate")
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    x, y, _ = plate.pos
    offset = max(0.20, (plate.size[1] + pudding.size[1]) / 2 + 0.04)
    robot.grasp(pudding)
    robot.place_at(x, y - offset)
