def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    plate_pos = tuple(plate.pos)
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())
    px, py, _ = plate.pos
    dx, dy, _ = pudding.size
    right_edge = py - (plate.size[1] + dy) / 2
    obstacles = [o for o in objects if o is not plate and o is not pudding]

    for gap in (0.04, 0.035, 0.05, 0.025, 0.02, 0.065,
                0.015, 0.011, 0.005, 0.075, 0.08):
        y = right_edge - gap
        for offset in (0, -0.03, 0.03, -0.06, 0.06):
            x = px + offset
            if all(
                abs(x - o.pos[0]) >= (dx + o.size[0]) / 2 + 0.002
                or abs(y - o.pos[1]) >= (dy + o.size[1]) / 2 + 0.002
                for o in obstacles
            ):
                robot.grasp(pudding)
                robot.place_at(x, y)
                return
