def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower().split()),
        key=lambda o: o.description.lower() != "white mug",
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    x, y, _ = plate.pos
    clearance = (max(plate.size[1], mug.size[1]) + pudding.size[1]) / 2 + 0.005
    right_y = max(y + clearance, round((y + 0.10) * 20) / 20)
    robot.grasp(pudding)
    robot.place_at(round(x * 20) / 20, right_y)
