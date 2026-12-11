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

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.02 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.02)

    def on(a, b):
        return dxy(a.pos, b.pos) < 0.06 and a.pos[2] > b.pos[2] + 0.005

    class GraspFail(Exception):
        pass

    def grab(o):
        p0 = o.pos
        for _ in range(4):
            try:
                robot.grasp(o)
                return
            except Exception:
                pass
            o = min((k for k in robot.objects() if k.category == o.category),
                    key=lambda k: d3(k, p0))
        raise GraspFail()

    def free(o, gap=0.07):
        keep = [k for k in robot.objects() if k is not o]
        cands = [(x * 0.05, y * 0.05) for x in range(-5, 5) for y in range(-6, 7)]
        good = [c for c in cands
                if all(dxy(c, k.pos) - rad(k) - rad(o) > gap for k in keep)]
        good.sort(key=lambda c: dxy(c, o.pos))
        return good or [(o.pos[0] + 0.15, o.pos[1])]

    def move_away(o):
        spots = free(o)
        grab(o)
        for c in spots[:3]:
            try:
                robot.place_at(c[0], c[1])
                return
            except Exception:
                pass

    cnt = {"s": 0, "t": 0}

    def stack(a, b):
        grab(a)
        k = cnt["s"]
        cnt["s"] += 1
        if k % 3 != 2:
            try:
                robot.place_on(b)
                return
            except Exception:
                pass
        robot.place_at(b.pos[0], b.pos[1])

    def to_tray(o):
        grab(o)
        t = tray()
        k = cnt["t"]
        cnt["t"] += 1
        if k % 2 == 0:
            for _ in range(3):
                try:
                    robot.place_on(t)
                    return
                except Exception:
                    pass
        offs = [(0.0, 0.0), (0.06, 0.0), (-0.06, 0.0), (0.0, 0.03)]
        j = (k // 2) % len(offs)
        for c in offs[j:] + offs[:j]:
            try:
                robot.place_at(t.pos[0] + c[0], t.pos[1] + c[1])
                return
            except Exception:
                pass

    bs = bowls()
    if len(bs) < 2:
        return
    st = {"l": max(bs, key=lambda o: o.pos[1]).pos,
          "r": min(bs, key=lambda o: o.pos[1]).pos}

    def ident():
        bs = bowls()
        r, l = min(((x, y) for x in bs for y in bs if x is not y),
                   key=lambda p: d3(p[0], st["r"]) + d3(p[1], st["l"]))
        if dxy(r.pos, l.pos) < 0.06 and r.pos[2] > l.pos[2]:
            r, l = l, r
        st["r"], st["l"] = r.pos, l.pos
        return r, l

    mode, fails = 0, 0
    for _ in range(24):
        t = tray()
        r, l = ident()
        if in_tray(r, t) and on(l, r):
            return
        ok = True
        try:
            if in_tray(r, t):
                if on(r, l):
                    move_away(r)
                else:
                    stack(l, r)
                    r2, l2 = ident()
                    ok = on(l2, r2)
            elif in_tray(l, t):
                move_away(l)
            elif on(l, r) and mode == 0:
                to_tray(r)
                r2, l2 = ident()
                ok = in_tray(r2, tray())
            elif on(l, r) or on(r, l):
                move_away(l if on(l, r) else r)
            elif mode == 1:
                to_tray(r)
                r2, l2 = ident()
                ok = in_tray(r2, tray())
            else:
                stack(l, r)
                r2, l2 = ident()
                ok = on(l2, r2)
        except Exception:
            ok = False
        if not ok:
            fails += 1
            if fails >= 2:
                mode, fails = 1 - mode, 0
