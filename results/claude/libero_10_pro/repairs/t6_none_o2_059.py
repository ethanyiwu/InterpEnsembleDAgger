def program(robot):
    def find(pred):
        return next((o for o in robot.objects() if pred(o)), None)

    is_plate = lambda o: o.category == "plate"
    is_pudding = lambda o: "pudding" in o.description.lower()
    def is_white_mug(o):
        return o.category == "mug" and "white" in o.description.lower()
    radius = lambda o: math.hypot(o.size[0], o.size[1]) / 2
    held = [None]
    off = [0.0, 0.0]
    corr = [0.0, 0.0]
    stuck = set()
    moved = {}

    def on_plate(o, plate):
        table = plate.pos[2] - plate.size[2] / 2
        dx, dy = abs(o.pos[0] - plate.pos[0]), abs(o.pos[1] - plate.pos[1])
        bottom = o.pos[2] - o.size[2] / 2
        inside = (dx < plate.size[0] / 2 + 0.02 and dy < plate.size[1] / 2 + 0.02
                  and bottom > table - 0.01)
        overlap = dx < (plate.size[0] + o.size[0]) / 2 and dy < (plate.size[1] + o.size[1]) / 2
        return inside or (overlap and bottom > table + 0.005)

    def place(fn, *args):
        try:
            fn(*args)
            return True
        except PrimitiveError:
            return False

    def put_back():
        g = held[0] or robot.gripper_pos()
        if not place(robot.place_at, g[0], g[1]):
            g = robot.gripper_pos()
            place(robot.place_at, g[0], g[1])

    def free(x, y, r, skip):
        plate = find(is_plate)
        if abs(x) > 0.25 or abs(y) > 0.25:
            return False
        if math.hypot(x - plate.pos[0], y - plate.pos[1]) < radius(plate) + r + 0.03:
            return False
        if abs(x - plate.pos[0]) < 0.12 and plate.pos[1] - 0.25 < y < plate.pos[1]:
            return False
        for o in robot.objects():
            if o.description != skip and math.hypot(o.pos[0] - x, o.pos[1] - y) < radius(o) + r + 0.02:
                return False
        return True

    def clear_around(t):
        plate = find(is_plate)
        for o in robot.objects():
            if (o.description == t.description or o.description in stuck or is_plate(o)
                    or on_plate(o, plate) or (is_white_mug(o) and mug_ok())):
                continue
            need = radius(o) + radius(t) + 0.06
            if math.hypot(o.pos[0] - t.pos[0], o.pos[1] - t.pos[1]) >= need:
                continue
            a0 = math.atan2(o.pos[1] - t.pos[1], o.pos[0] - t.pos[0])
            R = need + 0.05
            cands = list(targets()) if (is_pudding(o) and mug_ok()) else []
            for i in range(13):
                a = a0 + (1 if i % 2 else -1) * ((i + 1) // 2) * math.pi / 6
                x, y = t.pos[0] + R * math.cos(a), t.pos[1] + R * math.sin(a)
                if free(x, y, radius(o), o.description):
                    cands.append((x, y))
            if not cands:
                grid = [(-0.22 + 0.04 * i, -0.22 + 0.04 * j) for i in range(12) for j in range(12)]
                grid = [(x, y) for x, y in grid if free(x, y, radius(o), o.description)
                        and math.hypot(x - t.pos[0], y - t.pos[1]) >= need]
                grid.sort(key=lambda p: math.hypot(p[0] - o.pos[0], p[1] - o.pos[1]))
                cands = grid[:6]
            if not cands:
                stuck.add(o.description)
                continue
            d = o.description
            moved[d] = moved.get(d, 0) + 1
            if moved[d] >= 2:
                stuck.add(d)
            if pick(lambda q, d=d: q.description == d, clear=False):
                if not any(place(robot.place_at, x, y) for x, y in cands):
                    put_back()
                    stuck.add(d)
            else:
                stuck.add(d)

    def pick(pred, clear=True):
        for i in range(3):
            o = find(pred)
            if o is None:
                return False
            try:
                robot.grasp(o)
            except PrimitiveError:
                if clear:
                    clear_around(o)
                continue
            held[0] = o.pos
            n, g = find(pred), robot.gripper_pos()
            if i == 0 and n is not None and math.dist(n.pos, o.pos) < 0.003:
                place(robot.place_at, g[0], g[1])
                continue
            if n is not None and math.hypot(n.pos[0] - g[0], n.pos[1] - g[1]) < 0.15:
                off[0], off[1] = n.pos[0] - g[0], n.pos[1] - g[1]
            else:
                off[0], off[1] = 0.0, 0.0
            return True
        return False

    def mug_ok():
        m, plate = find(is_white_mug), find(is_plate)
        return m is not None and on_plate(m, plate)

    def place_mug(k):
        plate = find(is_plate)
        cx, cy = plate.pos[0], plate.pos[1]
        if k % 2 == 0 and place(robot.place_on, plate):
            return (cx, cy)
        px, py = cx + corr[0], cy + corr[1]
        opts = [(px, py), (px, py - 0.02), (px, py + 0.02), (px - 0.02, py), (px + 0.02, py), (cx, cy)]
        if math.hypot(off[0], off[1]) > 0.01:
            opts.insert(0 if corr == [0.0, 0.0] else 1, (cx - off[0], cy - off[1]))
        for j in range(len(opts)):
            t = opts[(k // 2 + j) % len(opts)] if j or corr != [0.0, 0.0] else opts[0]
            if place(robot.place_at, *t):
                return t
        if place(robot.place_on, plate):
            return (cx, cy)
        put_back()
        return None

    def plate_edge(plate):
        right_edge = plate.pos[1] - plate.size[1] / 2
        edge = right_edge
        for o in robot.objects():
            if not (is_pudding(o) or is_plate(o)) and on_plate(o, plate):
                edge = min(edge, o.pos[1] - o.size[1] / 2)
        return right_edge, edge

    def pudding_ok():
        p, plate = find(is_pudding), find(is_plate)
        right_edge, edge = plate_edge(plate)
        return (right_edge - 0.15 < p.pos[1] < right_edge
                and p.pos[1] + p.size[1] / 2 < edge + 0.01
                and abs(p.pos[0] - plate.pos[0]) < plate.size[0] / 2 + 0.04
                and p.pos[2] < plate.pos[2] + 0.05)

    def targets():
        plate, pudding = find(is_plate), find(is_pudding)
        half_y = pudding.size[1] / 2
        right_edge, edge = plate_edge(plate)
        lo = min(right_edge, edge) - 0.14
        out = []
        for gap in (0.04, 0.06, 0.03, 0.08):
            ty = max(min(edge - half_y - gap, right_edge - half_y - 0.03), lo)
            for dx in (0.0, 0.03, -0.03):
                x, y = plate.pos[0] + dx, ty
                if all(is_pudding(o) or is_plate(o) or on_plate(o, plate)
                       or math.hypot(o.pos[0] - x, o.pos[1] - y) >= radius(o) + radius(pudding) + 0.01
                       for o in robot.objects()):
                    out.append((x, y))
        return out or [(plate.pos[0], right_edge - 0.06)]

    for attempt in range(20):
        mug_stuck = False
        if not mug_ok():
            mug_stuck = True
            m0 = find(is_white_mug)
            if pick(is_white_mug):
                start = held[0]
                t = place_mug(attempt)
                m, plate = find(is_white_mug), find(is_plate)
                if m is not None and m0 is not None and math.dist(m.pos, m0.pos) > 0.01:
                    mug_stuck = False
                if t is not None and m is not None and not mug_ok():
                    lim = 0.08
                    clip = lambda v: max(-lim, min(lim, v))
                    still = start is not None and math.hypot(m.pos[0] - start[0], m.pos[1] - start[1]) < 0.01
                    if not still and math.hypot(m.pos[0] - t[0], m.pos[1] - t[1]) < 0.2:
                        corr[0] = clip(t[0] - m.pos[0])
                        corr[1] = clip(t[1] - m.pos[1])
                    else:
                        corr[0], corr[1] = 0.0, 0.0
            if not mug_ok():
                m = find(is_white_mug)
                if m is not None:
                    clear_around(m)
        if (mug_ok() or mug_stuck) and not pudding_ok():
            ts = targets()
            x, y = ts[attempt % len(ts)]
            if pick(is_pudding):
                if not place(robot.place_at, x, y):
                    if not any(place(robot.place_at, x, y) for x, y in ts):
                        put_back()
            if not pudding_ok():
                p = find(is_pudding)
                if p is not None:
                    clear_around(p)
        if mug_ok() and pudding_ok():
            break
