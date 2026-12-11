def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    plate_pos = tuple(plate.pos)
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    px, py, pz = plate.pos
    dx, dy, dz = pudding.size
    gap = 0.006
    right_y = py - max(0.14, (plate.size[1] + dy) / 2 + gap)
    box_top = pz - plate.size[2] / 2 + dz
    obstacles = sorted(
        (o for o in objects if o is not pudding and o is not plate
         and o.pos[2] - o.size[2] / 2 < box_top + 0.02),
        key=lambda o: o.pos[1] + o.size[1] / 2,
        reverse=True,
    )

    def placement(offset):
        x = px + offset * plate.size[0]
        y = right_y
        for o in obstacles:
            ox, oy, _ = o.pos
            sx, sy, _ = o.size
            clearance = (sy + dy) / 2 + gap
            if abs(x - ox) < (sx + dx) / 2 + gap and abs(y - oy) < clearance:
                y = oy - clearance
        return 2 * (x - px) ** 2 + (y - right_y) ** 2, x, y

    _, x, y = min(placement(offset) for offset in (0, -0.25, 0.25, -0.5, 0.5))
    robot.grasp(pudding)
    robot.place_at(x, y)
