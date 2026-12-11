def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d(p, q):
        return math.dist(p[:2], q[:2])

    mark = []

    def in_tray(o):
        if any(d(o.pos, m) < 0.05 for m in mark):
            return True
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def stacked(top, bot):
        return d(top.pos, bot.pos) < 0.08 and top.pos[2] > bot.pos[2] + 0.002

    b0 = bowls()
    sx = max(o.pos[0] for o in b0) - min(o.pos[0] for o in b0)
    sy = max(o.pos[1] for o in b0) - min(o.pos[1] for o in b0)
    if sx > sy and sy < 0.03:
        b0 = sorted(b0, key=lambda o: -o.pos[0])
    elif sy >= sx and sx >= 0.02:
        b0 = sorted(b0, key=lambda o: -o.pos[1])
    else:
        b0 = sorted(b0, key=lambda o: o.pos[1])
    S = {'L': b0[-1].pos, 'R': b0[0].pos}

    def get(k):
        return min(bowls(), key=lambda o: math.dist(o.pos, S[k]))

    def refresh(k, est):
        j = 'R' if k == 'L' else 'L'
        bs = bowls()
        iy = min(range(len(bs)), key=lambda i: math.dist(bs[i].pos, S[j]))
        rest = [o for i, o in enumerate(bs) if i != iy]
        S[j] = bs[iy].pos
        S[k] = min(rest, key=lambda o: d(o.pos, est)).pos

    def fixids():
        a, b = get('L'), get('R')
        if d(a.pos, b.pos) < 0.08 and a.pos[2] + 0.002 < b.pos[2]:
            S['L'], S['R'] = b.pos, a.pos

    def free(c, o, others, m):
        return all(d(c, x.pos) >= (max(o.size[:2]) + max(x.size[:2])) / 2 + m for x in others)

    def spot(o, m):
        t = tray()
        others = [x for x in robot.objects() if x.category != "tray" and math.dist(x.pos, o.pos) > 1e-3]
        best = None
        for i in range(-5, 6):
            for j in range(-5, 6):
                c = (i * 0.05, j * 0.055)
                if (abs(c[0] - t.pos[0]) < (t.size[0] + o.size[0]) / 2 + 0.02
                        and abs(c[1] - t.pos[1]) < (t.size[1] + o.size[1]) / 2 + 0.02):
                    continue
                if not free(c, o, others, m):
                    continue
                s = d(c, o.pos)
                if best is None or s < best[0]:
                    best = (s, c)
        return best[1] if best else None

    def tidy():
        for x in robot.objects():
            if x.category in ("bowl", "tray") or in_tray(x):
                continue
            if not any(d(x.pos, b.pos) < (max(x.size[:2]) + max(b.size[:2])) / 2 + 0.05 for b in bowls()):
                continue
            c = spot(x, 0.05)
            if not c:
                continue
            try:
                robot.grasp(x)
            except PrimitiveError:
                continue
            try:
                robot.place_at(c[0], c[1])
            except PrimitiveError:
                try:
                    robot.place_at(x.pos[0], x.pos[1])
                except PrimitiveError:
                    pass

    def move(k, tg):
        o = get(k)
        old = o.pos
        try:
            robot.grasp(o)
        except PrimitiveError:
            return None
        ok = True
        try:
            if isinstance(tg, tuple):
                robot.place_at(tg[0], tg[1])
                est = tg
            else:
                robot.place_on(tg)
                est = tg.pos
        except PrimitiveError:
            ok, est = False, old
            pts = [] if isinstance(tg, tuple) else [(tg.pos[0], tg.pos[1])]
            pts += [(old[0] + dx, old[1] + dy) for dx, dy in
                    ((0, 0), (0.08, 0), (-0.08, 0), (0, 0.08), (0, -0.08))]
            for p in pts:
                try:
                    robot.place_at(p[0], p[1])
                    est = p
                    break
                except PrimitiveError:
                    pass
        refresh(k, est)
        if ok and not isinstance(tg, tuple) and tg.category == "tray":
            n = get(k).pos
            if d(n, old) > 0.05:
                mark.append(n)
        return ok

    def to_tray(k):
        t, o = tray(), get(k)
        x, y = t.pos[0], t.pos[1]
        hx = max(t.size[0] / 2 - o.size[0] / 2 - 0.01, 0)
        hy = max(t.size[1] / 2 - o.size[1] / 2 - 0.01, 0)
        for tg in (t, (x, y), (x + hx, y), (x - hx, y), (x, y + hy), (x, y - hy)):
            r = move(k, tg)
            if in_tray(get(k)) or (r and tg is t):
                return True
            if r is None:
                return False
        return False

    tidy()
    rin = False
    for _ in range(6):
        fixids()
        L, R = get('L'), get('R')
        rin = rin or in_tray(R)
        if stacked(L, R) and rin:
            return
        if not rin:
            if to_tray('R'):
                rin = True
                if stacked(get('L'), get('R')):
                    return
            elif stacked(L, R):
                c = spot(get('L'), 0.03)
                if c:
                    move('L', c)
                continue
            else:
                move('L', get('R'))
                continue
        old = get('L').pos
        if move('L', get('R')):
            L, R = get('L'), get('R')
            if stacked(L, R) or math.dist(L.pos, old) < 1e-3:
                return
