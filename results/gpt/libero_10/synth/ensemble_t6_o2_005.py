def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects if o.category == "mug" and "white" in o.description.lower())
    plate = next(o for o in objects if o.category == "plate")
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    x, y, _ = plate.pos
    clearance = (plate.size[1] + pudding.size[1]) / 2 + 0.005
    target_y = max(round((y + 0.10) * 20) / 20, y + clearance)
    robot.grasp(pudding)
    robot.place_at(round(x * 20) / 20, target_y)
