def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_pudding = lambda o: "pudding" in o.description.lower()
    is_white_mug = lambda o: o.category == "mug" and "white" in o.description.lower()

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
        plate, pudding = find(is_plate), find(is_pudding)
        pud_half = math.hypot(pudding.size[0], pudding.size[1]) / 2
        gap = (0.03, 0.05, 0.02)[attempt % 3]
        right_edge = plate.pos[1] - plate.size[1] / 2
        edge = right_edge
        for o in robot.objects():
            if not is_pudding(o) and not is_plate(o) and on_plate(o, plate):
                edge = min(edge, o.pos[1] - o.size[1] / 2)
        lo = right_edge - 0.13
        tx, ty = plate.pos[0], max(edge - pud_half - gap, lo)

        def blocked(x, y):
            for o in robot.objects():
                if is_pudding(o) or is_plate(o) or abs(o.pos[2] - plate.pos[2]) > 0.2:
                    continue
                r = max(o.size[0], o.size[1]) / 2 + pud_half + 0.01
                if math.hypot(o.pos[0] - x, o.pos[1] - y) < r:
                    return True
            return False

        for dx, dy in ((0.0, 0.0), (0.0, -0.03), (0.03, 0.0), (-0.03, 0.0),
                       (0.03, -0.03), (-0.03, -0.03), (0.0, -0.06)):
            x, y = tx + dx, ty + dy
            if y >= lo and not blocked(x, y):
                return x, y
        return tx, ty

    mug_err = [0.0, 0.0]
    pud_err = [0.0, 0.0]
    mug_fail = 0
    for attempt in range(8):
        if not mug_ok():
            if pick(is_white_mug):
                plate = find(is_plate)
                ax, ay = plate.pos[0] - mug_err[0], plate.pos[1] - mug_err[1]
                if mug_fail % 2 == 0:
                    robot.place_on(plate)
                else:
                    robot.place_at(ax, ay)
                m = find(is_white_mug)
                mug_err[0] += m.pos[0] - (plate.pos[0] if mug_fail % 2 == 0 else ax)
                mug_err[1] += m.pos[1] - (plate.pos[1] if mug_fail % 2 == 0 else ay)
                mug_err = [max(-0.08, min(0.08, e)) for e in mug_err]
            if not mug_ok():
                mug_fail += 1
        if not pudding_ok():
            tx, ty = target(attempt)
            if pick(is_pudding):
                ax, ay = tx - pud_err[0], ty - pud_err[1]
                robot.place_at(ax, ay)
                p = find(is_pudding)
                pud_err[0] += p.pos[0] - ax - pud_err[0] * 0 if False else 0
                pud_err = [max(-0.08, min(0.08, pud_err[0] + p.pos[0] - tx)),
                           max(-0.08, min(0.08, pud_err[1] + p.pos[1] - ty))]
        if mug_ok() and pudding_ok():
            break
