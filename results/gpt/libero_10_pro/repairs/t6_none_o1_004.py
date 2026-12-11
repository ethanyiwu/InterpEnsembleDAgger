def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    x, y, _ = plate.pos
    clearance = (max(plate.size[1], mug.size[1]) + pudding.size[1]) / 2
    target_y = y - max(0.10, clearance + 0.025)
    if any(
        abs(o.pos[0] - x) < (o.size[0] + pudding.size[0]) / 2 + 0.01
        and abs(o.pos[1] - target_y) < (o.size[1] + pudding.size[1]) / 2 + 0.01
        for o in objects if o not in (plate, mug, pudding)
    ):
        target_y = y - max(0.18, clearance + 0.05)

    robot.grasp(pudding)
    robot.place_at(x, target_y)
