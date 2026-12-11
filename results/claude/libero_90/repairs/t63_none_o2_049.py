def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d(p, q):
        return math.dist(p[:2], q[:2])

    def seg(p, a, b):
        ax, ay = b[0] - a[0], b[1] - a[1]
        t = max(0, min(1, ((p[0] - a[0]) * ax + (p[1] - a[1]) * ay) / ((ax * ax + ay * ay) or 1e-9)))
        return math.dist(p[:2], (a[0] + t * ax, a[1] + t * ay))

    def in_tray(o):
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def stacked(top, bot):
        return d(top.pos, bot.pos) < 0.06 and top.pos[2] > bot.pos[2]

    b0 = sorted(bowls(), key=lambda o: o.pos[1])
    P = [b0[-1].pos, b0[0].pos]  # [left, right]

    def get():
        a, b = bowls()[:2]
        if (math.dist(a.pos, P[0]) + math.dist(b.pos, P[1])
                > math.dist(a.pos, P[1]) + math.dist(b.pos, P[0])):
            a, b = b, a
        return a, b

    def update(k):
        a, b = bowls()[:2]
        if d(a.pos, b.pos) < 0.06:
            top_is_L = P[0][2] > P[1][2] if d(P[0], P[1]) < 0.06 else k == 0
            hi, lo = (a, b) if a.pos[2] > b.pos[2] else (b, a)
            P[0], P[1] = (hi.pos, lo.pos) if top_is_L else (lo.pos, hi.pos)
            return
        if math.dist(a.pos, P[1 - k]) > math.dist(b.pos, P[1 - k]):
            a, b = b, a
        P[1 - k], P[k] = a.pos, b.pos

    def tray_spots(o):
        t = tray()
        hx = max(t.size[0] / 2 - o.size[0] / 2 - 0.01, 0)
        return [(t.pos[0], t.pos[1]), (t.pos[0] + hx, t.pos[1]), (t.pos[0] - hx, t.pos[1])]

    def act(k, targets, ok):
        for tg in targets:
            o = get()[k]
            old = o.pos
            try:
                robot.grasp(o)
            except PrimitiveError:
                continue
            try:
                if isinstance(tg, tuple):
                    robot.place_at(tg[0], tg[1])
                else:
                    robot.place_on(tg)
            except PrimitiveError:
                for dx, dy in ((0, 0), (0.08, 0), (-0.08, 0), (0, 0.08), (0, -0.08)):
                    try:
                        robot.place_at(old[0] + dx, old[1] + dy)
                        break
                    except PrimitiveError:
                        pass
            update(k)
            if ok():
                return

    def clear_path():
        L, R = get()
        t = tray()
        others = [o for o in robot.objects() if d(o.pos, L.pos) > 1e-3 and o.category != "tray"]
        cands = []
        for r in (0.12, 0.18):
            for i in range(12):
                a = i * math.pi / 6
                c = (L.pos[0] + r * math.cos(a), L.pos[1] + r * math.sin(a))
                if abs(c[0]) > 0.25 or abs(c[1]) > 0.28:
                    continue
                if (abs(c[0] - t.pos[0]) < (t.size[0] + L.size[0]) / 2 + 0.01
                        and abs(c[1] - t.pos[1]) < (t.size[1] + L.size[1]) / 2 + 0.01):
                    continue
                if any(d(c, o.pos) < (L.size[0] + max(o.size[:2])) / 2 + 0.02 for o in others):
                    continue
                cands.append((min(seg(c, R.pos, t.pos), 0.15), -r, c))
        tgs = sorted(tray_spots(L)[1:], key=lambda s: d(s, L.pos))
        tgs += [c for _, _, c in sorted(cands, reverse=True)[:2]]
        old = L.pos
        act(0, tgs, lambda: d(get()[0].pos, old) > 0.03)

    stack_first = False
    fails = 0
    for _ in range(8):
        L, R = get()
        if stacked(L, R) and in_tray(L) and in_tray(R):
            return
        if stacked(R, L) or (not in_tray(R) and (stacked(L, R) or not stack_first)):
            old = R.pos
            if in_tray(L) and not stacked(R, L):
                tgs = sorted(tray_spots(R)[1:], key=lambda s: -d(s, L.pos))
            else:
                tgs = [tray()] + tray_spots(R)
            act(1, tgs, lambda: in_tray(get()[1]) and not stacked(*get()[::-1]))
            if d(get()[1].pos, old) < 0.01 and not stacked(L, R):
                fails += 1
                oldL = get()[0].pos
                if fails < 2:
                    clear_path()
                if fails >= 2 or d(get()[0].pos, oldL) < 0.03:
                    stack_first = True
        else:
            act(0, [R, (R.pos[0], R.pos[1])], lambda: stacked(*get()))
