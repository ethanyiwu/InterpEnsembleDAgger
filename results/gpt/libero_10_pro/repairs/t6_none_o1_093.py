def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug"
         and "white" in o.description.lower().split()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    plate_pos = tuple(plate.pos)
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    for extra in (0, 0.05):
        plate = min((o for o in objects if o.category == "plate"),
                    key=lambda o: math.dist(o.pos, plate_pos))
        pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
        px, py, _ = plate.pos
        dx, dy, _ = pudding.size
        gap = 0.012
        edge = py - (plate.size[1] + dy) / 2
        target_y = edge - gap - extra
        spots = []
        for offset in (0, -0.03, 0.03, -0.06, 0.06, -0.09, 0.09):
            if abs(offset) >= (plate.size[0] + dx) / 2:
                continue
            x, y = px + offset, target_y
            blocked = []
            for obj in objects:
                if obj is not pudding and abs(x - obj.pos[0]) < (dx + obj.size[0]) / 2 + gap:
                    clearance = (dy + obj.size[1]) / 2 + gap
                    blocked.append((obj.pos[1] + clearance, obj.pos[1] - clearance))
            for hi, lo in sorted(blocked, reverse=True):
                if lo < y < hi:
                    y = lo
            spots.append((target_y - y + 2 * abs(offset), x, y))

        _, x, y = min(spots)
        robot.grasp(pudding)
        robot.place_at(x, y)
        objects = robot.objects()
        placed = next(o for o in objects if o.description == pudding.description)
        if placed.pos[1] <= edge - gap / 2:
            return
