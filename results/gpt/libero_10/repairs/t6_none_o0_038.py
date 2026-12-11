def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    plate_pos = plate.pos
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    description = pudding.description
    obstacles = [o for o in objects if o is not plate and o is not pudding]
    px, py, _ = plate.pos
    dx, dy, _ = pudding.size
    edge = py - (plate.size[1] + dy) / 2

    for offset in (0, -0.03, 0.03, -0.06, 0.06):
        x = px + offset
        for gap in (0.05, 0.02, 0.025, 0.03, 0.015, 0.011, 0.005,
                    0.035, 0.04, 0.06, 0.065, 0.075, 0.08):
            y = edge - gap
            if any(abs(x - o.pos[0]) < (dx + o.size[0]) / 2 + 0.002
                   and abs(y - o.pos[1]) < (dy + o.size[1]) / 2 + 0.002
                   for o in obstacles):
                continue

            previous_pos = pudding.pos
            robot.grasp(pudding)
            robot.place_at(x, y)
            pudding = min((o for o in robot.objects() if o.description == description),
                          key=lambda o: math.dist(o.pos[:2], (x, y)))
            actual_x, actual_y, _ = pudding.pos
            if (actual_y <= py - (plate.size[1] + pudding.size[1]) / 2
                    and abs(actual_x - px) <= (plate.size[0] + pudding.size[0]) / 2):
                return
            if pudding.pos == previous_pos:
                return
