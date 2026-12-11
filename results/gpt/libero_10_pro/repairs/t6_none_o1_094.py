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
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    name = pudding.description
    px, py, _ = plate.pos
    dx, dy, _ = pudding.size
    gap = 0.012
    reach = (plate.size[0] + dx) / 2
    edge = py - (plate.size[1] + dy) / 2

    preferred, spots = [], []
    for extra in (0, 0.05, 0.10, 0.15):
        row = []
        for offset in (0, -0.03, 0.03, -0.06, 0.06, -0.09, 0.09):
            if abs(offset) >= reach:
                continue
            x, y = px + offset, edge - gap - extra
            blocked = []
            for obj in objects:
                if obj is not pudding and abs(x - obj.pos[0]) < (dx + obj.size[0]) / 2 + gap:
                    clearance = (dy + obj.size[1]) / 2 + gap
                    blocked.append((obj.pos[1] + clearance, obj.pos[1] - clearance))
            for hi, lo in sorted(blocked, reverse=True):
                if lo < y < hi:
                    y = lo
            row.append((edge - y + 2 * abs(offset), x, y))
        if extra <= 0.05:
            preferred.append(min(row))
        spots.extend(row)

    tried = set()
    for _, x, y in preferred + sorted(spots):
        if (x, y) in tried:
            continue
        tried.add((x, y))
        robot.grasp(pudding)
        robot.place_at(x, y)
        pudding = next(o for o in robot.objects() if o.description == name)
        if abs(pudding.pos[0] - px) < reach and pudding.pos[1] <= edge - gap / 2:
            return
