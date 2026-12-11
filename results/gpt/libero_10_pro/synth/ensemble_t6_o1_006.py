def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.lower() != "white mug",
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    px, py, _ = plate.pos
    half_width = plate.size[0] / 2
    x = min(max(0.15, px - half_width), px + half_width)
    y = max(0.10, py + (plate.size[1] + pudding.size[1]) / 2 + 0.01)

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(x, y)
