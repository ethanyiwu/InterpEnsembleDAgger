def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.lower() != "white mug",
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    x = round(plate.pos[0] * 20) / 20
    offset = (max(plate.size[1], mug.size[1]) + pudding.size[1]) / 2 + 0.01
    y = round(plate.pos[1] + offset, 2)

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(x, y)
