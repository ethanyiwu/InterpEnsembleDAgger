def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug"
         and "white" in o.description.lower().split()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    plate_pos = plate.pos
    robot.grasp(mug)
    robot.place_on(plate)

    for gap in (0.02, 0.05):
        objects = robot.objects()
        plate = min((o for o in objects if o.category == "plate"),
                    key=lambda o: math.dist(o.pos, plate_pos))
        pudding = next(o for o in objects
                       if "chocolate pudding" in o.description.lower())
        px, py, _ = plate.pos
        dx, dy, _ = pudding.size
        right_edge = py - plate.size[1] / 2
        spots = []

        for offset in (0, -0.03, 0.03, -0.06, 0.06, -0.09, 0.09):
            if abs(offset) >= (plate.size[0] + dx) / 2:
                continue
            x, y = px + offset, right_edge - dy / 2 - gap
            blocked = []
            for obj in objects:
                if obj is pudding or abs(x - obj.pos[0]) >= (dx + obj.size[0]) / 2 + gap:
                    continue
                clearance = (dy + obj.size[1]) / 2 + gap
                blocked.append((obj.pos[1] + clearance, obj.pos[1] - clearance))
            for upper, lower in sorted(blocked, reverse=True):
                if lower < y < upper:
                    y = lower
            spots.append((py - y + 2 * abs(offset), x, y))

        _, x, y = min(spots)
        robot.grasp(pudding)
        robot.place_at(x, y)
        placed = next(o for o in robot.objects()
                      if "chocolate pudding" in o.description.lower())
        if placed.pos[1] + placed.size[1] / 2 <= right_edge:
            return
