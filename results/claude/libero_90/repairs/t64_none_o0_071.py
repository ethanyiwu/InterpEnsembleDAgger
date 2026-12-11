def program(robot):
    def d2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def scene():
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        return tray, [o for o in objs if o.category == "bowl"]

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def stacked(a, b):
        r = max(b.size[0], b.size[1]) / 2
        return d2(a.pos, b.pos) < r * r and a.pos[2] > b.pos[2] - 0.002

    def pick(o):
        for _ in range(2):
            try:
                robot.grasp(o)
                return True
            except PrimitiveError:
                pass
        return False

    def snap():
        return [b.pos for b in scene()[1]]

    def unchanged(s):
        return all(any(d2(b.pos, p) < 1e-4 and abs(b.pos[2] - p[2]) < 0.003 for p in s)
                   for b in scene()[1])

    def locate():
        tray, bs = scene()
        L = min(bs, key=lambda o: d2(o.pos, lp) + 0.1 * o.pos[2])
        rest = [o for o in bs if o is not L] or [L]
        R = min(rest, key=lambda o: -1 if stacked(o, L) else d2(o.pos, rp))
        return tray, L, R

    def clear():
        tray, bs = scene()
        for o in robot.objects():
            if o.category in ("bowl", "tray") or in_tray(o, tray):
                continue
            gx = abs(o.pos[0] - tray.pos[0]) - (tray.size[0] + o.size[0]) / 2
            gy = abs(o.pos[1] - tray.pos[1]) - (tray.size[1] + o.size[1]) / 2
            if max(gx, gy) > 0.05:
                continue

            def score(p):
                s = min([math.sqrt(d2(p, b.pos)) - 0.09 for b in bs] + [1])
                g = max(abs(p[0] - tray.pos[0]) - tray.size[0] / 2,
                        abs(p[1] - tray.pos[1]) - tray.size[1] / 2)
                w = min(0.27 - abs(p[0]), 0.27 - abs(p[1]))
                return min(s, g - 0.05, w)

            cands = [(o.pos[0] + 0.14 * math.cos(k * math.pi / 4),
                      o.pos[1] + 0.14 * math.sin(k * math.pi / 4)) for k in range(8)]
            best = max(cands, key=score)
            if score(best) <= score(o.pos) + 0.01:
                continue
            if pick(o):
                robot.place_at(*best)

    def to_tray():
        nonlocal lp, rp, stale, l_in_tray, L_held
        n = 0
        for _ in range(4):
            tray, L, R = locate()
            if in_tray(L, tray):
                return True
            if R is not L and stacked(R, L):
                if not pick(R):
                    return False
                dy = -0.15 if tray.pos[1] > L.pos[1] else 0.15
                rp = (L.pos[0], L.pos[1] + dy)
                robot.place_at(rp[0], rp[1])
                continue
            s = snap()
            if not pick(L):
                return False
            if n == 0:
                robot.place_on(tray)
            else:
                robot.place_at(tray.pos[0], tray.pos[1])
            n += 1
            if unchanged(s):
                stale = True
                l_in_tray = True
                L_held = L
                return True
            lp = (tray.pos[0], tray.pos[1])
            tray, L, R = locate()
            lp = L.pos
        tray, L, R = locate()
        return in_tray(L, tray)

    def stack():
        nonlocal rp, stale
        if l_in_tray:
            # observation is stale: L's reported pose is old, but the object
            # handle still refers to the bowl now sitting in the tray
            tray, L, R = locate()
            Lb = L_held if L_held is not None else L
            if R is Lb:
                R = next((o for o in scene()[1] if o is not Lb), None)
            if R is None:
                return True
            if pick(R):
                robot.place_on(Lb)
            return True
        for i in range(3):
            tray, L, R = locate()
            if R is L or stacked(R, L):
                return True
            s = snap()
            if not pick(R):
                return False
            if i % 2 == 0:
                robot.place_on(L)
            else:
                robot.place_at(L.pos[0], L.pos[1])
            if unchanged(s):
                stale = True
                return True
            rp = L.pos
        tray, L, R = locate()
        return R is L or stacked(R, L)

    stale = False
    l_in_tray = False
    L_held = None
    tray, bs = scene()
    if not bs:
        return
    bs = sorted(bs, key=lambda o: o.pos[1])
    rp, lp = bs[0].pos, bs[-1].pos
    if len(bs) < 2:
        to_tray()
        return

    pr = next(((a, b) for a in bs for b in bs
               if a is not b and stacked(a, b) and a.pos[2] >= b.pos[2]), None)
    if pr:
        a, b = pr
        if in_tray(b, tray):
            return
        top_left = a.pos[1] > b.pos[1]
        if not pick(a):
            return
        dy = -0.15 if tray.pos[1] > b.pos[1] else 0.15
        moved = (b.pos[0], b.pos[1] + dy)
        robot.place_at(moved[0], moved[1])
        lp, rp = (moved, b.pos) if top_left else (b.pos, moved)

    clear()
    for _ in range(3):
        ok = to_tray()
        if not ok:
            continue
        stack()
        if stale:
            return
        tray, L, R = locate()
        if in_tray(L, tray) and (R is L or stacked(R, L)):
            return
