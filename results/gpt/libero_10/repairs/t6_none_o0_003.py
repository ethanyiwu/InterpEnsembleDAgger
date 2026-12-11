def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    x, y, _ = plate.pos
    dx, dy, _ = pudding.size
    edge = y - (plate.size[1] + dy) / 2
    target_y = edge - 0.05
    for gap in (0.02, 0.035, 0.05, 0.065):
        candidate_y = edge - gap
        if all(
            o is pudding
            or o is mug
            or abs(x - o.pos[0]) >= (dx + o.size[0]) / 2 + 0.01
            or abs(candidate_y - o.pos[1]) >= (dy + o.size[1]) / 2 + 0.01
            for o in objects
        ):
            target_y = candidate_y
            break

    robot.grasp(pudding)
    robot.place_at(x, target_y)
