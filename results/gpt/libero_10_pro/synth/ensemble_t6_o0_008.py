def program(robot):
    import math

    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower().split()),
        key=lambda o: o.description.lower().strip() != "white mug",
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    x, y, _ = plate.pos
    clearance = (max(plate.size[1], mug.size[1]) + pudding.size[1]) / 2 + 0.005
    target_x = round(x * 20) / 20
    target_y = math.ceil((y + clearance) * 20) / 20
    robot.grasp(pudding)
    robot.place_at(target_x, target_y)
