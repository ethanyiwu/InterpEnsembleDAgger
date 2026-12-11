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
            except Exception:
                continue
            if not any(dxy(k.pos, p0) < 0.01 and abs(k.pos[2] - p0[2]) < 0.01
                       for k in robot.objects() if k.category == o.category):
                return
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

    def to_tray(o, t):
        grab(o)
        for _ in range(3):
            try:
                robot.place_on(t)
                return
            except Exception:
                pass
        for c in [(0.0, 0.0), (0.06, 0.0), (-0.06, 0.0)]:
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

    tray_first = False
    table_fail = 0
    for _ in range(24):
        t = tray()
        r, l = ident()
        if in_tray(r, t) and on(l, r):
            return
        try:
            if in_tray(r, t):
                if on(r, l):
                    move_away(r)
                else:
                    grab(l)
                    robot.place_on(r)
            elif in_tray(l, t):
                move_away(l)
            elif on(l, r):
                if tray_first:
                    move_away(l)
                else:
                    tray_first = True
                    to_tray(r, t)
            elif on(r, l):
                move_away(r)
            elif tray_first:
                to_tray(r, t)
            else:
                grab(l)
                robot.place_on(r)
                r2, l2 = ident()
                if not on(l2, r2):
                    table_fail += 1
                    if table_fail >= 2:
                        tray_first = True
        except GraspFail:
            pass
        except Exception:
            if not tray_first:
                table_fail += 1
                if table_fail >= 2:
                    tray_first = True
