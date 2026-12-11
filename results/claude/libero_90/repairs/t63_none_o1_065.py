def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def dxy(p, q):
        return math.hypot(p[0] - q[0], p[1] - q[1])

    def d3(o, p):
        return dxy(o.pos, p) + abs(o.pos[2] - p[2])

    def rad(o):
        return max(o.size[0], o.size[1]) / 2

    def segd(p, a, b):
        ax, ay = b[0] - a[0], b[1] - a[1]
        L = ax * ax + ay * ay or 1e-9
        u = max(0.0, min(1.0, ((p[0] - a[0]) * ax + (p[1] - a[1]) * ay) / L))
        return math.hypot(p[0] - a[0] - u * ax, p[1] - a[1] - u * ay)

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.02 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.02)

    def stacked(a, b):
        return dxy(a.pos, b.pos) < 0.08

    def grab(o):
        p0 = o.pos
        for _ in range(3):
            try:
                robot.grasp(o)
                return
            except Exception:
                pass
            o = min(bowls(), key=lambda k: d3(k, p0))
        raise Exception("grasp failed")

    def put(target, x, y, use_at):
        if not use_at:
            for _ in range(3):
                try:
                    robot.place_on(target)
                    return
                except Exception:
                    pass
        robot.place_at(x, y)

    def move_away(o, ok=lambda c: True, ref=None):
        ref = ref or o.pos
        others = [k for k in robot.objects() if k is not o]
        cands = [(x * 0.05, y * 0.05) for x in range(-5, 5) for y in range(-6, 7)]
        good = [c for c in cands if ok(c) and
                all(dxy(c, k.pos) - rad(k) - rad(o) > 0.07 for k in others)]
        c = min(good, key=lambda c: dxy(c, ref)) if good else (o.pos[0] + 0.15, o.pos[1])
        grab(o)
        robot.place_at(c[0], c[1])

    bs = bowls()
    if len(bs) < 2:
        return
    st = {"l": max(bs, key=lambda o: o.pos[1]).pos,
          "r": min(bs, key=lambda o: o.pos[1]).pos}

    def ident():
        bs = bowls()
        r, l = min(((x, y) for x in bs for y in bs if x is not y),
                   key=lambda p: d3(p[0], st["r"]) + d3(p[1], st["l"]))
        if stacked(r, l) and r.pos[2] > l.pos[2] + 0.003:
            r, l = l, r
        st["r"], st["l"] = r.pos, l.pos
        return r, l

    tries = {"tray": 0, "stack": 0, "clear": 0, "relay": 0}
    for _ in range(120):
        t = tray()
        r, l = ident()
        rin, lin = in_tray(r, t), in_tray(l, t)
        if rin and stacked(l, r):
            return
        close = dxy(l.pos, r.pos) < rad(l) + rad(r) + 0.04
        blocked = segd(l.pos, r.pos, t.pos) < rad(l) + rad(r) + 0.03
        rp, tp, m = r.pos, t.pos, rad(l) + rad(r) + 0.05
        try:
            if stacked(l, r):
                move_away(l)
            elif lin and not rin:
                move_away(l)
            elif not rin and (close or blocked) and tries["clear"] < 3:
                tries["clear"] += 1
                move_away(l, ok=lambda c: segd(c, rp, tp) > m)
            elif not rin and tries["tray"] >= 4 and tries["relay"] < 2 and tries["tray"] % 4 == 0:
                tries["relay"] += 1
                tries["tray"] += 1
                lp = l.pos
                move_away(r, ok=lambda c: segd(lp, c, tp) > m, ref=tp)
            elif not rin:
                n = tries["tray"]
                tries["tray"] += 1
                grab(r)
                t = tray()
                offs = [(0, 0), (0.03, 0), (-0.03, 0), (0, 0.02), (0, -0.02)]
                ox, oy = offs[(n // 3) % len(offs)]
                put(t, t.pos[0] + ox, t.pos[1] + oy, n % 3 == 2)
            else:
                n = tries["stack"]
                tries["stack"] += 1
                grab(l)
                r = min(bowls(), key=lambda k: d3(k, st["r"]))
                put(r, r.pos[0], r.pos[1], n % 3 == 2)
        except Exception:
            pass
