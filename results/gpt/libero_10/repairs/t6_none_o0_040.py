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
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    description = pudding.description
    px, py, _ = plate.pos

    def beside(o):
        return (py - o.pos[1] >= (plate.size[1] + o.size[1]) / 2
                and abs(px - o.pos[0]) < (plate.size[0] + o.size[0]) / 2)

    if beside(pudding):
        return

    for gap in (0.02, 0.08, 0.14, 0.005, 0.05, 0.20, 0.03, 0.065):
        for fraction in (0, -0.6, 0.6, -0.9, 0.9, -0.3, 0.3):
            dx, dy, _ = pudding.size
            x = px + fraction * (plate.size[0] + dx) / 2
            y = py - (plate.size[1] + dy) / 2 - gap
            if any(o is not pudding
                   and abs(x - o.pos[0]) < (dx + o.size[0]) / 2 + 0.002
                   and abs(y - o.pos[1]) < (dy + o.size[1]) / 2 + 0.002
                   for o in objects):
                continue

            robot.grasp(pudding)
            robot.place_at(x, y)
            objects = robot.objects()
            pudding = min((o for o in objects if o.description == description),
                          key=lambda o: math.dist(o.pos[:2], (x, y)))
            if beside(pudding):
                return

    raise RuntimeError("Could not place the chocolate pudding to the right of the plate")
