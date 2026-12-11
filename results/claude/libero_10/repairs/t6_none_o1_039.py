def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    S = {'lift': False, 'same': 0, 'blind': False, 'dec': False,
         'u': 0, 'ud': False, 'stale': False}
    moved = set()
    placed = set()
    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()
    lo = lambda o, k: o.pos[k] - o.size[k] / 2
    clip = lambda v: max(-0.15, min(0.15, v))
    dist = lambda a, b: math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    def mug_xy():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03
                and abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.03)

    def mug_ok():
        p, m = find(is_plate), find(is_mug)
        return mug_xy() and lo(m, 2) > lo(p, 2) - 0.01

    def pud_ok():
        p, d = find(is_plate), find(is_pud)
        return (d.pos[1] < p.pos[1] - p.size[1] / 2
                and p.pos[1] - d.pos[1] < p.size[1] / 2 + 0.17
                and abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.05)

    def free(x, y, r):
        for o in robot.objects():
            if is_pud(o) or is_plate(o) or (is_mug(o) and (S['blind'] or mug_ok())):
                continue
            if (abs(o.pos[0] - x) < o.size[0] / 2 + r + 0.02
                    and abs(o.pos[1] - y) < o.size[1] / 2 + r + 0.02):
                return False
        return True

    def clear(x, y, hx, hy, skip, m):
        return all(skip(o) or abs(o.pos[0] - x) >= o.size[0] / 2 + hx + m
                   or abs(o.pos[1] - y) >= o.size[1] / 2 + hy + m
                   for o in robot.objects())

    def others_of(pred):
        return [o for o in robot.objects()
                if not (pred(o) or is_plate(o) or is_mug(o) or is_pud(o))
                and o.description not in moved]

    def declutter(pred, b=None):
        if S['stale']:
            return
        t = find(pred)
        if b is None:
            others = others_of(pred)
            if not others:
                return
            b = min(others, key=lambda o: dist(o, t))
        moved.add(b.description)
        p = find(is_plate)
        tg = [find(is_mug), find(is_pud)]
        hx, hy = b.size[0] / 2, b.size[1] / 2
        cs = [(i * 0.03, j * 0.03) for i in range(-7, 7) for j in range(-9, 10)]
        cs = [c for c in cs
              if all(math.hypot(c[0] - u.pos[0], c[1] - u.pos[1]) > 0.27 for u in tg)
              and not (abs(c[0] - p.pos[0]) < p.size[0] / 2 + hx + 0.08
                       and lo(p, 1) - 0.25 < c[1] < p.pos[1] + p.size[1] / 2 + hy + 0.03)
              and clear(c[0], c[1], hx, hy, lambda o: o.description == b.description, 0.03)]
        if not cs:
            return
        x, y = min(cs, key=lambda c: math.hypot(c[0] - b.pos[0], c[1] - b.pos[1]))
        b0 = tuple(b.pos)
        try:
            robot.grasp(b)
            robot.place_at(x, y)
            placed.add(b.description)
            if tuple(find(lambda o: o.description == b.description).pos) == b0:
                S['u'] += 1
                S['ud'] = True
            else:
                S['u'] = 0
        except PrimitiveError:
            pass

    def crowded(pred, r=0.25):
        t = find(pred)
        return any(dist(o, t) < r for o in others_of(pred))

    def move_plate(m=0.02):
        if S['blind'] or S['stale']:
            return
        p, d = find(is_plate), find(is_pud)
        hx, hy = p.size[0] / 2, p.size[1] / 2
        r = max(d.size[0], d.size[1]) / 2
        cs = [(i * 0.02, j * 0.02) for i in range(-5, 6) for j in range(-6, 7)]
        cs = [c for c in cs if clear(c[0], c[1], hx, hy, is_plate, m)
              and clear(c[0], c[1] - hy - r - 0.03, r, r,
                        lambda o: is_plate(o) or is_pud(o), m)]
        if not cs:
            return
        x, y = min(cs, key=lambda c: math.hypot(c[0], c[1]))
        if math.hypot(x, y) > math.hypot(p.pos[0], p.pos[1]) - 0.03:
            return
        off = [0.0, 0.0]
        for _ in range(3):
            q = find(is_plate)
            if math.hypot(q.pos[0] - x, q.pos[1] - y) < 0.05:
                return
            x0, y0, z0 = q.pos
            try:
                robot.grasp(q)
                robot.place_at(x - off[0], y - off[1])
            except PrimitiveError:
                pass
            q = find(is_plate)
            if q.pos[2] > z0 + 0.02:
                try:
                    robot.place_at(x0, y0)
                except PrimitiveError:
                    pass
                continue
            if math.hypot(q.pos[0] - x0, q.pos[1] - y0) <= 0.01:
                return
            ex, ey = q.pos[0] - x, q.pos[1] - y
            if abs(ex) < 0.2 and abs(ey) < 0.2:
                off[0] = clip(off[0] + ex)
                off[1] = clip(off[1] + ey)

    def pud_targets():
        p, d = find(is_plate), find(is_pud)
        r = max(d.size[0], d.size[1]) / 2
        if S['blind']:
            edge = min(lo(p, 1), p.pos[1] - find(is_mug).size[1] / 2)
        else:
            edge = min(lo(p, 1), lo(find(is_mug), 1)) if mug_xy() else lo(p, 1)
        ts = [(p.pos[0] + dx, edge - r - gap)
              for gap in (0.03, 0.05, 0.02, 0.07) for dx in (0.0, -0.03, 0.03, -0.06)]
        ts = [t for t in ts if p.pos[1] - t[1] < p.size[1] / 2 + 0.16]
        good = [t for t in ts if free(t[0], t[1], r)]
        return good or ts

    def pud_space():
        d = find(is_pud)
        r = max(d.size[0], d.size[1]) / 2
        return any(free(t[0], t[1], r) for t in pud_targets())

    def attempt(pred, goal, ok, use_on=False, n=4):
        off = [0.0, 0.0]
        S['same'] = 0
        for i in range(n):
            if ok():
                return True
            if S['stale']:
                S['blind'] = True
                if find(pred).description in placed:
                    return False
            o = find(pred)
            x0, y0, z0 = o.pos
            err = False
            try:
                robot.grasp(o)
                if find(pred).pos[2] > z0 + 0.01:
                    S['lift'] = True
                tx, ty = goal(i)
                on = use_on and i % 2 == 0
                if on:
                    robot.place_on(find(is_plate))
                else:
                    robot.place_at(tx - off[0], ty - off[1])
                placed.add(o.description)
                o = find(pred)
                if math.hypot(o.pos[0] - x0, o.pos[1] - y0) > 0.01:
                    ex, ey = o.pos[0] - tx, o.pos[1] - ty
                    if not on:
                        ex, ey = ex + off[0], ey + off[1]
                    if abs(ex) < 0.2 and abs(ey) < 0.2:
                        off[0] = clip(ex if on else off[0] + (ex - off[0]))
                        off[1] = clip(ey if on else off[1] + (ey - off[1]))
            except PrimitiveError:
                err = True
            o = find(pred)
            if not err and tuple(o.pos) == (x0, y0, z0):
                S['same'] += 1
                S['u'] += 1
                if S['u'] >= 2 and S['ud']:
                    S['stale'] = S['blind'] = True
                    return False
            else:
                S['same'] = 0
                if not err:
                    S['u'] = 0
            if S['same'] >= 2:
                if not S['dec'] and crowded(pred, 0.35):
                    S['dec'] = True
                    S['same'] = 0
                    declutter(pred)
                    if S['u'] >= 2 and S['ud']:
                        S['stale'] = S['blind'] = True
                        return False
                    continue
                S['blind'] = True
                return False
            if i >= 1 and math.hypot(o.pos[0] - x0, o.pos[1] - y0) < 0.005:
                declutter(pred)
        return ok()

    def pud_goal(i):
        ts = pud_targets()
        return ts[i % len(ts)]

    def mug_goal(i):
        p = find(is_plate)
        return p.pos[0], p.pos[1]

    mug = lambda n=4: attempt(is_mug, mug_goal, mug_ok, True, n)
    pud = lambda n=4: attempt(is_pud, pud_goal, pud_ok, False, n)

    def run():
        if not mug(3):
            if S['blind']:
                pud(1)
                return
            move_plate(0.02)
            mug()
            if S['blind']:
                pud(1)
                return
        if not pud(3):
            if S['blind']:
                return
            if not mug_ok():
                move_plate(0.02)
            pud()
        for _ in range(3):
            if S['blind'] or (mug_ok() and pud_ok()):
                break
            mug(3)
            if S['blind']:
                break
            pud(3)

    def clear_near():
        for o in others_of(lambda o: False):
            if ((not mug_ok() and dist(o, find(is_mug)) < 0.3)
                    or (not pud_ok() and dist(o, find(is_pud)) < 0.3)):
                declutter(is_mug, o)

    clear_near()

    d0, m0 = find(is_pud), find(is_mug)
    if not mug_ok() and not pud_ok() and dist(d0, m0) < 0.2:
        pud(3)
        S['blind'] = False
        S['lift'] = False

    p0 = find(is_plate)
    if (not mug_ok() and math.hypot(p0.pos[0], p0.pos[1]) > 0.13
            and not pud_space()):
        move_plate(0.05)

    run()

    if not (mug_ok() and pud_ok()):
        S['dec'] = False
        if not mug_ok():
            declutter(is_mug)
            S['blind'] = False
            S['lift'] = False
            mug(3)
        if mug_ok() and not pud_ok():
            S['blind'] = False
            pud(3)

    for _ in range(2):
        if S['stale'] or (mug_ok() and pud_ok()):
            break
        moved.clear()
        clear_near()
        S.update(blind=False, lift=False, dec=True, same=0)
        if not mug_ok():
            mug(4)
        S['blind'] = False
        S['same'] = 0
        if mug_ok() and not pud_ok():
            pud(4)
