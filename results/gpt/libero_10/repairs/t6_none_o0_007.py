def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects if o.category == "mug" and "white" in o.description.lower())
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    x, y, _ = plate.pos
    dx, dy, _ = pudding.size
    edge = y - (plate.size[1] + dy) / 2

    for offset in (0, -0.03, 0.03, -0.06, 0.06):
        tx = x + offset
        for gap in (0.011, 0.02, 0.035, 0.04, 0.05, 0.065, 0.08):
            ty = edge - gap
            if all(
                abs(tx - o.pos[0]) >= (dx + o.size[0]) / 2 + 0.01
                or abs(ty - o.pos[1]) >= (dy + o.size[1]) / 2 + 0.01
                for o in objects if o is not pudding
            ):
                robot.grasp(pudding)
                robot.place_at(tx, ty)
                return
