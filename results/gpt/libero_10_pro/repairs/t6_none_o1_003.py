def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.lower().strip() != "white mug",
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    width = max(plate.size[1], mug.size[1])
    offset = max(0.18, (width + pudding.size[1]) / 2 + 0.05)
    robot.grasp(pudding)
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
