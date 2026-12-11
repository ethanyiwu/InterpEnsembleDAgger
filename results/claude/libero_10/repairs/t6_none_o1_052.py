def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()
    key = lambda o: is_plate(o) or is_mug(o) or is_pud(o)
    lo = lambda o, k: o.pos[k] - o.size[k] / 2
    rad = lambda o: max(o.size[0], o.size[1]) / 2
    clip = lambda v: max(-0.1, min(0.1, v))
    dxy = lambda o, x, y: math.hypot(o.pos[0] - x, o.pos[1] - y)
    same = lambda o, q: all(abs(a - b) < 1e-6 for a, b in zip(o.pos, q))
    gap = lambda a, b: max(abs(a.pos[k] - b.pos[k]) - (a.size[k] + b.size[k]) / 2 for k in (0, 1))
    stale = [False]

    def mug_ok():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03
                and abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.03
                and lo(m, 2) > lo(p, 2) - 0.01)

    def pud_ok():
        p, d = find(is_plate), find(is_pud)
        return (d.pos[1] < lo(p, 1)
                and p.pos[1] - d.pos[1] < p.size[1] / 2 + 0.17
                and abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.05)

    def clear(x, y, hx, hy, skip, m=0.02):
        return all(skip(o) or abs(o.pos[0] - x) >= o.size[0] / 2 + hx + m
                   or abs(o.pos[1] - y) >= o.size[1] / 2 + hy + m
                   for o in robot.objects())

    def move(o, x, y):
        p0, desc = o.pos, o.description
        try:
            robot.grasp(o)
            robot.place_at(x, y)
        except PrimitiveError:
            return
        if same(find(lambda q: q.description == desc), p0):
            stale[0] = True

    def pud_targets(free=False):
        p, d, m = find(is_plate), find(is_pud), find(is_mug)
        r = rad(d)
        ok = mug_ok()
        if ok:
            edge = min(lo(p, 1), lo(m, 1))
        else:
            edge = min(lo(p, 1), p.pos[1] - rad(m)) - 0.03
        gs = (0.04, 0.06, 0.03, 0.08)
        ts = [(p.pos[0] + dx, edge - r - g) for g in gs
              for dx in (0.0, -0.03, 0.03)]
        ts = [t for t in ts if p.pos[1] - t[1] < p.size[1] / 2 + 0.15]
        skip = lambda o: is_pud(o) or is_plate(o) or (is_mug(o) and ok)
        good = [t for t in ts if clear(t[0], t[1], r, r, skip)]
        return good if free else (good or ts or [(p.pos[0], lo(p, 1) - r - 0.04)])

    def park(b):
        p, m, d = find(is_plate), find(is_mug), find(is_pud)
        tx, ty = p.pos[0], lo(p, 1) - 0.1
        hx, hy = b.size[0] / 2, b.size[1] / 2
        cs = [(i * 0.03, j * 0.03) for i in range(-7, 7) for j in range(-9, 10)]
        cs = [c for c in cs
              if math.hypot(c[0] - p.pos[0], c[1] - p.pos[1]) > 0.3
              and math.hypot(c[0] - tx, c[1] - ty) > 0.22
              and dxy(m, *c) > 0.2 and dxy(d, *c) > 0.2
              and clear(c[0], c[1], hx, hy, lambda o: o.description == b.description, 0.03)]
        if cs:
            move(b, *min(cs, key=lambda c: dxy(b, *c)))

    def park_near_plate():
        p = find(is_plate)
        bs = [b for b in robot.objects() if not key(b) and dxy(b, p.pos[0], p.pos[1]) < 0.27]
        for b in sorted(bs, key=lambda b: dxy(b, p.pos[0], p.pos[1])):
            park(b)

    def move_plate():
        p, d = find(is_plate), find(is_pud)
        hx, hy, r = p.size[0] / 2, p.size[1] / 2, rad(d)
        cs = [(i * 0.02, j * 0.02) for i in range(-5, 6) for j in range(-6, 7)]
        cs = [c for c in cs if clear(c[0], c[1], hx, hy, is_plate, 0.05)
              and clear(c[0], c[1] - hy - r - 0.04, r, r,
                        lambda o: is_plate(o) or is_pud(o), 0.05)]
        if cs:
            x, y = min(cs, key=lambda c: math.hypot(*c))
            if math.hypot(x, y) < math.hypot(p.pos[0], p.pos[1]) - 0.03:
                move(p, x, y)

    def place_mug(n=4):
        for k in range(n):
            if mug_ok() or (k and stale[0]):
                return
            p, m = find(is_plate), find(is_mug)
            p0 = m.pos
            try:
                robot.grasp(m)
                if k % 2 == 0:
                    robot.place_on(p)
                else:
                    robot.place_at(p.pos[0], p.pos[1])
            except PrimitiveError:
                continue
            if same(find(is_mug), p0):
                stale[0] = True
                return

    def place_pud(n=4):
        off = [0.0, 0.0]
        for k in range(n):
            if pud_ok() or (k and stale[0]):
                return
            ts = pud_targets()
            tx, ty = ts[k % len(ts)]
            cx, cy = tx - off[0], ty - off[1]
            d = find(is_pud)
            p0 = d.pos
            try:
                robot.grasp(d)
                robot.place_at(cx, cy)
            except PrimitiveError:
                continue
            d = find(is_pud)
            if same(d, p0):
                stale[0] = True
                return
            if abs(d.pos[0] - tx) < 0.15 and abs(d.pos[1] - ty) < 0.15:
                off = [clip(d.pos[0] - cx), clip(d.pos[1] - cy)]

    park_near_plate()
    p = find(is_plate)
    if not mug_ok() and math.hypot(p.pos[0], p.pos[1]) > 0.13 and not pud_targets(True):
        move_plate()

    d, m, p = find(is_pud), find(is_mug), find(is_plate)
    near_plate = (abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03
                  and abs(d.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.03)
    if not mug_ok() and not pud_ok() and (near_plate or gap(d, m) < 0.02):
        place_pud(2)

    for it in range(3):
        if (mug_ok() and pud_ok()) or (it and stale[0]):
            break
        if it and not mug_ok():
            park_near_plate()
            move_plate()
        place_mug()
        place_pud()
