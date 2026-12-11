def program(robot):
    def find(pred):
        return next((o for o in robot.objects() if pred(o)), None)

    is_plate = lambda o: o.category == "plate"
    is_pudding = lambda o: "pudding" in o.description.lower()
    is_white_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    radius = lambda o: math.hypot(o.size[0], o.size[1]) / 2

    def free(x, y, r, skip):
        plate = find(is_plate)
        if abs(x) > 0.3 or abs(y) > 0.3:
            return False
        if math.hypot(x - plate.pos[0], y - plate.pos[1]) < radius(plate) + r + 0.03:
            return False
        if abs(x - plate.pos[0]) < 0.12 and plate.pos[1] - 0.25 < y < plate.pos[1]:
            return False
        for o in robot.objects():
            if o.description == skip:
                continue
            if math.hypot(o.pos[0] - x, o.pos[1] - y) < radius(o) + r + 0.02:
                return False
        return True

    def clear_around(t):
        for o in robot.objects():
            if o.description == t.description or is_plate(o):
                continue
            d = math.hypot(o.pos[0] - t.pos[0], o.pos[1] - t.pos[1])
            need = radius(o) + radius(t) + 0.02
            if d >= need:
                continue
            a0 = math.atan2(o.pos[1] - t.pos[1], o.pos[0] - t.pos[0])
            R = need + 0.05
            for i in range(7):
                for s in (1, -1):
                    a = a0 + s * i * math.pi / 6
                    x, y = t.pos[0] + R * math.cos(a), t.pos[1] + R * math.sin(a)
                    if free(x, y, radius(o), o.description):
                        desc = o.description
                        if pick(lambda q, d=desc: q.description == d, clear=False):
                            place(robot.place_at, x, y)
                        break
                else:
                    continue
                break

    def pick(pred, clear=True):
        ok = False
        for _ in range(3):
            o = find(pred)
            if o is None:
                return False
            z0 = o.pos[2]
            try:
                robot.grasp(o)
            except PrimitiveError:
                ok = False
                if clear:
                    clear_around(o)
                continue
            ok = True
            h = find(pred)
            g = robot.gripper_pos()
            reach = max(0.08, radius(h) + 0.05)
            if h.pos[2] > z0 + 0.01 or math.dist(h.pos, g) < reach:
                return True
            if clear:
                clear_around(h)
        return ok

    def place(fn, *args):
        try:
            fn(*args)
        except PrimitiveError:
            pass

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
        pud_half = max(pudding.size[0], pudding.size[1]) / 2
        gap = (0.02, 0.03, 0.01)[attempt % 3]
        right_edge = plate.pos[1] - plate.size[1] / 2
        edge = right_edge
        for o in robot.objects():
            if not (is_pudding(o) or is_plate(o)) and on_plate(o, plate):
                edge = min(edge, o.pos[1] - o.size[1] / 2)
        lo = right_edge - 0.13
        tx, ty = plate.pos[0], max(edge - pud_half - gap, lo)

        def blocked(x, y):
            for o in robot.objects():
                if is_pudding(o) or is_plate(o) or on_plate(o, plate) \
                        or abs(o.pos[2] - plate.pos[2]) > 0.2:
                    continue
                if math.hypot(o.pos[0] - x, o.pos[1] - y) < radius(o) + pud_half + 0.01:
                    return True
            return False

        for dx, dy in ((0.0, 0.0), (0.0, -0.02), (0.02, 0.0), (-0.02, 0.0),
                       (0.02, -0.02), (-0.02, -0.02), (0.0, -0.04)):
            x, y = tx + dx, ty + dy
            if y >= lo and not blocked(x, y):
                return x, y
        return tx, ty

    for attempt in range(4):
        if not mug_ok():
            if pick(is_white_mug):
                place(robot.place_on, find(is_plate))
            if not mug_ok():
                continue
        if not pudding_ok():
            tx, ty = target(attempt)
            if pick(is_pudding):
                place(robot.place_at, tx, ty)
        if mug_ok() and pudding_ok():
            break
