def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    clearance = (plate.size[1] + pudding.size[1]) / 2 + 0.019
    robot.place_at(round(plate.pos[0] + 0.018, 3), round(plate.pos[1] + clearance, 3))
