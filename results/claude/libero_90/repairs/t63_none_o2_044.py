def program(robot):
    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def d(p, q):
        return math.dist(p[:2], q[:2])

    def gap(s, sz, p):
        return max(abs(s[0] - p.pos[0]) - (sz[0] + p.size[0]) / 2,
                   abs(s[1] - p.pos[1]) - (sz[1] + p.size[1]) / 2)

    b0 = sorted(bowls(), key=lambda o: o.pos[1])
    K = [b0[-1].pos, b0[0].pos]  # [left, right]

    def get():
        a, b = bowls()[:2]
        if d(a.pos, b.pos) < 0.06:
            if a.pos[2] < b.pos[2]:
                a, b = b, a
        elif (math.dist(a.pos, K[1]) + math.dist(b.pos, K[0])
              < math.dist(a.pos, K[0]) + math.dist(b.pos, K[1])):
            a, b = b, a
        K[0], K[1] = a.pos, b.pos
        return a, b

    L_ = lambda: get()[0]
    R_ = lambda: get()[1]

    def release(old):
        for dx, dy in ((0, 0), (0.08, 0), (-0.08, 0), (0, 0.08), (0, -0.08)):
            try:
                robot.place_at(old[0] + dx, old[1] + dy)
                return
            except PrimitiveError:
                pass

    def inside(o, t):
        hx = max(t.size[0] / 2 - o.size[0] / 2 - 0.01, 0)
        hy = max(t.size[1] / 2 - o.size[1] / 2 - 0.01, 0)
        return (min(max(o.pos[0], t.pos[0] - hx), t.pos[0] + hx),
                min(max(o.pos[1], t.pos[1] - hy), t.pos[1] + hy))

    def move(o, dest):
        old = o.pos
        try:
            robot.grasp(o)
        except PrimitiveError:
            return False
        try:
            if isinstance(dest, tuple):
                robot.place_at(dest[0], dest[1])
            else:
                try:
                    robot.place_on(dest)
                except PrimitiveError:
                    try:
                        robot.place_at(dest.pos[0], dest.pos[1])
                    except PrimitiveError:
                        if dest.category != "tray":
                            raise
                        s = inside(o, dest)
                        robot.place_at(s[0], s[1])
        except PrimitiveError:
            release(old)
        return not any(math.dist(p.pos, old) < 0.005 for p in robot.objects())

    def put(src, dst, hops=8):
        for _ in range(hops):
            move(src(), dst())
            o, g = src(), dst()
            tp = g if isinstance(g, tuple) else g.pos[:2]
            if in_tray(o, g) if getattr(g, "category", "") == "tray" else d(o.pos, tp) < 0.06:
                return True
            others = [p for p in robot.objects() if d(p.pos, o.pos) > 0.03]
            cands = [(o.pos[0] + r * math.cos(k * math.pi / 12), o.pos[1] + r * math.sin(k * math.pi / 12))
                     for r in (0.1, 0.06) for k in range(24)]
            cands = sorted((s for s in cands if d(s, tp) < d(o.pos, tp) - 0.02
                            and abs(s[0]) < 0.25 and abs(s[1]) < 0.35
                            and all(gap(s, o.size, p) > 0.01 for p in others)),
                           key=lambda s: d(s, tp))
            if not any(move(src(), s) for s in cands[:3]):
                return False
        return False

    def away(o, ref, rad):
        others = [p for p in robot.objects() if math.dist(p.pos, o.pos) > 1e-4]
        cand = [(x / 100, y / 100) for x in range(-18, 19, 3) for y in range(-27, 28, 3)]
        good = [s for s in cand if d(s, ref) >= rad
                and all(gap(s, o.size, p) > 0.03 for p in others)]
        return min(good, key=lambda s: d(s, o.pos)) if good else None

    def clear(tgt, rad=0.2):
        for o in robot.objects():
            if (o.category != "tray" and not in_tray(o, tray())
                    and 0.03 < d(o.pos, tgt.pos) < rad):
                s = away(o, tgt.pos, rad)
                if s:
                    move(o, s)

    def beside_R():
        R, t = get()[1], tray()
        ux, uy = t.pos[0] - R.pos[0], t.pos[1] - R.pos[1]
        n = math.hypot(ux, uy) or 1.0
        ux, uy = ux / n, uy / n
        r = (abs(ux) * t.size[0] + abs(uy) * t.size[1] + R.size[0]) / 2 + 0.03
        return (R.pos[0] + ux * r, R.pos[1] + uy * r)

    def done():
        t = tray()
        L, R = get()
        return in_tray(R, t) and in_tray(L, t) and d(L.pos, R.pos) < 0.06

    stack_first = [True]
    for rnd in range(14):
        if done():
            return
        L, R = get()
        stacked = d(L.pos, R.pos) < 0.06
        if stacked and not in_tray(R, tray()):
            if put(R_, tray):
                continue
            stack_first[0] = False
            L, R = get()
            if d(L.pos, R.pos) < 0.06:
                s = away(L, R.pos, 0.15)
                if s:
                    move(L, s)
            continue
        if not stacked and not stack_first[0] and not in_tray(R, tray()):
            if not put(R_, tray):
                if rnd % 2 == 0:
                    clear(get()[1])
                else:
                    put(tray, beside_R)
            continue
        L, R = get()
        if d(L.pos, R.pos) >= 0.06 and not put(L_, R_):
            if stack_first[0]:
                stack_first[0] = False
            elif rnd % 2:
                clear(get()[0])
