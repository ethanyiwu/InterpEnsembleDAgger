def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def dxy(p, q):
        return math.hypot(p[0] - q[0], p[1] - q[1])

    def d3(p, q):
        return math.sqrt(sum((a - b) ** 2 for a, b in zip(p, q)))

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def on(a, b):
        return dxy(a.pos, b.pos) < 0.06 and a.pos[2] > b.pos[2] + 0.005

    def near(p, ex=None):
        c = [o for o in bowls() if ex is None or d3(o.pos, ex) > 0.005]
        return min(c, key=lambda o: d3(o.pos, p))

    def put(dst, k, is_tray):
        if is_tray:
            ox = max(0.0, dst.size[0] / 2 - 0.06)
            opts = [None, (0, 0), (-ox, 0), (ox, 0)]
            o = opts[k % len(opts)]
        else:
            o = None if k % 2 == 0 else (0, 0)
        try:
            if o is None:
                robot.place_on(dst)
            else:
                robot.place_at(dst.pos[0] + o[0], dst.pos[1] + o[1])
            return
        except Exception:
            pass
        try:
            robot.place_at(dst.pos[0], dst.pos[1])
        except Exception:
            pass

    bs = bowls()
    if len(bs) < 2:
        return
    pl = max(bs, key=lambda o: o.pos[1]).pos
    pr = min(bs, key=lambda o: o.pos[1]).pos
    fails = 0
    stuck = 0

    for _ in range(20):
        t = tray()
        r = near(pr)
        l = near(pl, r.pos)
        pl, pr = l.pos, r.pos
        if not in_tray(r, t):
            src, dst, is_r = r, t, True
        elif on(l, r) and in_tray(l, t):
            return
        else:
            src, dst, is_r = l, r, False
        before = [o.pos for o in bowls()]
        try:
            robot.grasp(src)
        except Exception:
            fails += 1
            continue
        put(dst, fails, is_r)
        mv = [o for o in bowls() if min(d3(o.pos, q) for q in before) > 0.02]
        if mv:
            fails = 0
            p = max(mv, key=lambda o: o.pos[2]).pos
            if is_r:
                pr = p
            else:
                pl = p
            continue
        fails += 1
        if not is_r or fails < 4 or stuck >= 3:
            continue
        # Right bowl still stuck after trying placements: clear clutter once.
        r = near(pr)
        cl = sorted([o for o in robot.objects()
                     if o.category not in ("tray", "bowl")
                     and dxy(o.pos, r.pos) < 0.2 and not in_tray(o, t)],
                    key=lambda o: dxy(o.pos, r.pos))
        if not cl:
            continue
        o = cl[stuck % len(cl)]
        stuck += 1
        vx, vy = o.pos[0] - r.pos[0], o.pos[1] - r.pos[1]
        n = math.hypot(vx, vy) or 1.0
        try:
            robot.grasp(o)
            robot.place_at(o.pos[0] + vx / n * 0.1, o.pos[1] + vy / n * 0.1)
        except Exception:
            continue
