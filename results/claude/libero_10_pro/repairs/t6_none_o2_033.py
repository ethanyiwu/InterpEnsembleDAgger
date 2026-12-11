def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_pudding = lambda o: "pudding" in o.description.lower()
    is_white_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    radius = lambda o: math.hypot(o.size[0], o.size[1]) / 2

    def pick(pred):
        for _ in range(3):
            try:
                robot.grasp(find(pred))
                return True
            except PrimitiveError:
                continue
        return False

    def on_plate(o, plate, margin=0.03):
        return (abs(o.pos[0] - plate.pos[0]) < plate.size[0] / 2 + margin
                and abs(o.pos[1] - plate.pos[1]) < plate.size[1] / 2 + margin
                and o.pos[2] > plate.pos[2])

    def mug_ok():
        return on_plate(find(is_white_mug), find(is_plate))

    def pudding_ok():
        p, plate = find(is_pudding), find(is_plate)
        right_edge = plate.pos[1] - plate.size[1] / 2
        return (right_edge - 0.15 < p.pos[1] < right_edge
                and abs(p.pos[0] - plate.pos[0]) < plate.size[0] / 2 + 0.04
                and p.pos[2] < plate.pos[2] + 0.05)

    def target(attempt):
        plate, pudding, mug = find(is_plate), find(is_pudding), find(is_white_mug)
        pud_half = radius(pudding)
        gap = (0.04, 0.06, 0.05)[attempt % 3]
        right_edge = plate.pos[1] - plate.size[1] / 2
        # The white mug ends up on the plate: reserve its footprint in any orientation.
        edge = min(right_edge, plate.pos[1] - radius(mug))
        for o in robot.objects():
            if not is_pudding(o) and not is_plate(o) and not is_white_mug(o) and on_plate(o, plate):
                edge = min(edge, o.pos[1] - radius(o))
        lo = right_edge - 0.14
        tx, ty = plate.pos[0], max(edge - pud_half - gap, lo)

        def blocked(x, y):
            for o in robot.objects():
                if is_pudding(o) or is_plate(o) or abs(o.pos[2] - plate.pos[2]) > 0.2:
                    continue
                ox, oy = (plate.pos[0], plate.pos[1]) if is_white_mug(o) else (o.pos[0], o.pos[1])
                if math.hypot(ox - x, oy - y) < radius(o) + pud_half + 0.02:
                    return True
            return False

        for dx, dy in ((0.0, 0.0), (0.0, -0.03), (0.03, 0.0), (-0.03, 0.0),
                       (0.03, -0.03), (-0.03, -0.03), (0.0, -0.06)):
            x, y = tx + dx, ty + dy
            if y >= lo and not blocked(x, y):
                return x, y
        return tx, ty

    for attempt in range(3):
        if not mug_ok() and pick(is_white_mug):
            robot.place_on(find(is_plate))
        if not pudding_ok():
            tx, ty = target(attempt)
            if pick(is_pudding):
                robot.place_at(tx, ty)
        if mug_ok() and pudding_ok():
            break
