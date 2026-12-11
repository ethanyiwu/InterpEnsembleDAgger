def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    x, y, _ = plate.pos
    dx, dy, _ = pudding.size
    edge = y - (max(plate.size[1], mug.size[1]) + dy) / 2
    obstacles = [o for o in robot.objects() if o.description != pudding.description]

    for offset in (0, -0.03, 0.03, -0.06, 0.06):
        target_x = x + offset
        for gap in (0.02, 0.035, 0.05, 0.065, 0.08):
            target_y = edge - gap
            if all(
                abs(target_x - o.pos[0]) >= (dx + o.size[0]) / 2 + 0.01
                or abs(target_y - o.pos[1]) >= (dy + o.size[1]) / 2 + 0.01
                for o in obstacles
            ):
                robot.grasp(pudding)
                robot.place_at(target_x, target_y)
                return
