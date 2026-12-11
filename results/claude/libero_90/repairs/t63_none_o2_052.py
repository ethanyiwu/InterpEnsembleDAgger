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
        return d(top.pos, bot.pos) < 0.08 and top.pos[2] > bot.pos[2] + 0.005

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
        if d(a.pos, b.pos) < 0.08 and abs(a.pos[2] - b.pos[2]) > 0.005:
            hi, lo = (a, b) if a.pos[2] > b.pos[2] else (b, a)
            top_is_L = k == 0 or P[0][2] > P[1][2]
            P[0], P[1] = (hi.pos, lo.pos) if top_is_L else (lo.pos, hi.pos)
            return
        if math.dist(a.pos, P[1 - k]) > math.dist(b.pos, P[1 - k]):
            a, b = b, a
        P[1 - k], P[k] = a.pos, b.pos

    def done():
        L, R = get()
        return stacked(L, R) and in_tray(L) and in_tray(R)

    def move(k, tg):
        o = get()[k]
        old = o.pos
        try:
            robot.grasp(o)
        except PrimitiveError:
            return False
        ok = True
        try:
            if isinstance(tg, tuple):
                robot.place_at(tg[0], tg[1])
            else:
                robot.place_on(tg)
        except PrimitiveError:
            ok = False
            for dx, dy in ((0, 0), (0.08, 0), (-0.08, 0), (0, 0.08), (0, -0.08)):
                try:
                    robot.place_at(old[0] + dx, old[1] + dy)
                    break
                except PrimitiveError:
                    pass
        update(k)
        return ok

    def to_tray(k):
        t = tray()
        x, y = t.pos[0], t.pos[1]
        hx = max(t.size[0] / 2 - get()[k].size[0] / 2 - 0.01, 0)
        for tg in (t, (x, y), (x + hx, y), (x - hx, y)):
            move(k, tg)
            if in_tray(get()[k]):
                return True
        return False

    def free(k):
        o = get()[k]
        t = tray()
        others = [x for x in robot.objects() if x.category != "tray" and d(x.pos, o.pos) > 1e-3]
        best = None
        for i in range(-5, 6):
            for j in range(-5, 6):
                c = (i * 0.05, j * 0.055)
                if (abs(c[0] - t.pos[0]) < (t.size[0] + o.size[0]) / 2 + 0.02
                        and abs(c[1] - t.pos[1]) < (t.size[1] + o.size[1]) / 2 + 0.02):
                    continue
                if any(d(c, x.pos) < (o.size[0] + max(x.size[:2])) / 2 + 0.02 for x in others):
                    continue
                s = d(c, o.pos)
                if best is None or s < best[0]:
                    best = (s, c)
        if best:
            move(k, best[1])

    for _ in range(4):
        if done():
            return
        L, R = get()
        if stacked(R, L):
            free(1)
            continue
        if not in_tray(R):
            if stacked(L, R) or not to_tray(1):
                if not stacked(*get()):
                    move(0, get()[1])
                to_tray(1)
        if done():
            return
        L, R = get()
        if in_tray(R) and not stacked(R, L):
            move(0, R)
