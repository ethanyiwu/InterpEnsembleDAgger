def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower().split()),
        key=lambda o: o.description.lower().strip() != "white mug",
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    x, y, _ = plate.pos
    side_offset = (max(plate.size[1], mug.size[1]) + pudding.size[1]) / 2 + 0.027

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(round(x - 0.021, 3), round(y + side_offset, 3))
