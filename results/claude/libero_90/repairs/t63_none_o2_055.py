def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d(p, q):
        return math.dist(p[:2], q[:2])

    def in_tray(o):
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def stacked(top, bot):
        return d(top.pos, bot.pos) < 0.08 and top.pos[2] > bot.pos[2] + 0.002

    b0 = sorted(bowls(), key=lambda o: o.pos[1])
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

    def spot(o):
        t = tray()
        others = [x for x in robot.objects() if x.category != "tray" and math.dist(x.pos, o.pos) > 1e-3]
        best = None
        for i in range(-5, 6):
            for j in range(-5, 6):
                c = (i * 0.05, j * 0.055)
                if (abs(c[0] - t.pos[0]) < (t.size[0] + o.size[0]) / 2 + 0.02
                        and abs(c[1] - t.pos[1]) < (t.size[1] + o.size[1]) / 2 + 0.02):
                    continue
                if not free(c, o, others, 0.02):
                    continue
                s = d(c, o.pos)
                if best is None or s < best[0]:
                    best = (s, c)
        return best[1] if best else None

    def clear(k):
        o = get(k)
        j = 'R' if k == 'L' else 'L'
        near = [x for x in robot.objects()
                if x.category != "tray" and math.dist(x.pos, o.pos) > 1e-3 and not in_tray(x)
                and d(x.pos, o.pos) < (max(o.size[:2]) + max(x.size[:2])) / 2 + 0.06]
        for x in sorted(near, key=lambda x: d(x.pos, o.pos)):
            c = spot(x)
            if not c:
                continue
            if x.category == "bowl" and math.dist(x.pos, S[j]) < 1e-3:
                move(j, c, False)
            else:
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
            return True
        return False

    def move(k, tg, retry=True):
        o = get(k)
        old = o.pos
        try:
            robot.grasp(o)
        except PrimitiveError:
            if not (retry and clear(k)):
                return False
            o = get(k)
            old = o.pos
            try:
                robot.grasp(o)
            except PrimitiveError:
                return False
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
            for dx, dy in ((0, 0), (0.08, 0), (-0.08, 0), (0, 0.08), (0, -0.08)):
                try:
                    robot.place_at(old[0] + dx, old[1] + dy)
                    est = (old[0] + dx, old[1] + dy)
                    break
                except PrimitiveError:
                    pass
        refresh(k, est)
        return ok

    def stage(k):
        t, o = tray(), get(k)
        gx = (t.size[0] + o.size[0]) / 2 + 0.03
        gy = (t.size[1] + o.size[1]) / 2 + 0.03
        others = [x for x in robot.objects() if x.category != "tray" and math.dist(x.pos, o.pos) > 1e-3]
        cs = [(t.pos[0] + a, t.pos[1] + b) for a, b in ((gx, 0), (-gx, 0), (0, gy), (0, -gy))]
        cs = [c for c in cs if free(c, o, others, 0.01) and d(c, o.pos) > 0.02]
        if cs:
            move(k, min(cs, key=lambda c: d(c, o.pos)))

    def to_tray(k):
        for _ in range(2):
            t, o = tray(), get(k)
            x, y = t.pos[0], t.pos[1]
            hx = max(t.size[0] / 2 - o.size[0] / 2 - 0.01, 0)
            hy = max(t.size[1] / 2 - o.size[1] / 2 - 0.01, 0)
            for tg in (t, (x, y), (x + hx, y), (x - hx, y), (x, y + hy), (x, y - hy)):
                p = get(k).pos
                move(k, tg)
                if in_tray(get(k)):
                    return True
                if math.dist(get(k).pos, p) < 0.005:
                    break
            stage(k)
        return False

    stuck, tried, fails = False, False, 0
    for _ in range(8):
        fixids()
        L, R = get('L'), get('R')
        if stacked(L, R):
            if in_tray(R):
                return
            if stuck and not tried:
                tried = True
                if to_tray('R'):
                    continue
            c = spot(L)
            if c:
                move('L', c)
        elif stuck:
            move('L', get('R'))
        elif in_tray(R):
            move('L', R)
            fixids()
            if not stacked(get('L'), get('R')):
                fails += 1
                if fails >= 2:
                    stuck = True
                    c = spot(get('R'))
                    if c:
                        move('R', c)
        elif not to_tray('R'):
            stuck = True
            move('L', get('R'))
