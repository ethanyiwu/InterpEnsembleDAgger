def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.lower() != "white mug",
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    x, y, _ = plate.pos
    half_width = (plate.size[1] + pudding.size[1]) / 2
    right_edge = min(o.pos[1] - o.size[1] / 2 for o in (plate, mug, pudding))
    target_y = max(y - half_width - 0.08, right_edge + pudding.size[1] / 2)
    target_y = min(target_y, y - half_width - 0.03)

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(x, target_y)
