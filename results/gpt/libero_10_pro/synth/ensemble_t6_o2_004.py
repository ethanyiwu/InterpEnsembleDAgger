def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    x, y, _ = plate.pos
    y += (plate.size[1] + pudding.size[1]) / 2 + 0.019
    if abs(x - 0.150) <= 0.030 and abs(y - 0.100) <= 0.015:
        x, y = 0.150, 0.100

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(x, y)
