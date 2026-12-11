def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.lower() != "white mug",
    )
    pudding = min(
        (o for o in objects if "chocolate pudding" in o.description.lower()),
        key=lambda o: o.description.lower() != "chocolate pudding box",
    )

    robot.grasp(mug)
    robot.place_on(plate)

    x, y, _ = plate.pos
    offset = (max(plate.size[1], mug.size[1]) + pudding.size[1]) / 2 + 0.03
    robot.grasp(pudding)
    robot.place_at(x, y - offset)
