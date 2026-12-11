def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def snap():
        return tuple(sorted(tuple(o.pos) for o in robot.objects()))

    def dxy(p, q):
        return math.hypot(p[0] - q[0], p[1] - q[1])

    def d3(o, p):
        return dxy(o.pos, p) + abs(o.pos[2] - p[2])

    def rad(o):
        return max(o.size[0], o.size[1]) / 2

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.02 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.02)

    bs = bowls()
    if len(bs) < 2:
        return
    trk = {"l": max(bs, key=lambda o: o.pos[1]).pos,
           "r": min(bs, key=lambda o: o.pos[1]).pos}
    home_l = trk["l"]

    def pair():
        bs = bowls()
        return min(((x, y) for x in bs for y in bs if x is not y),
                   key=lambda p: d3(p[0], trk["r"]) + d3(p[1], trk["l"]))

    def steer(tg, ot, okey):
        hs = [o for o in robot.objects() if o.category not in ("bowl", "tray")] + [ot]
        h = min(hs, key=lambda o: dxy(o.pos, tg.pos) - rad(o))
        isb = h is ot
        others = [o for o in robot.objects() if o is not h and o is not tg]
        d = rad(tg) + rad(h) + 0.1
        cs = [(tg.pos[0] + d * math.cos(i * math.pi / 6), tg.pos[1] + d * math.sin(i * math.pi / 6))
              for i in range(12)]
        cs = [c for c in cs if abs(c[0]) < 0.25 and abs(c[1]) < 0.3] or cs
        c = max(cs, key=lambda c: min(dxy(c, o.pos) - rad(o) for o in others))
        try:
            robot.grasp(h)
            robot.place_at(c[0], c[1])
        except Exception:
            pass
        if isb:
            nb = min(bowls(), key=lambda o: dxy(o.pos, c))
            if dxy(nb.pos, c) < 0.05:
                trk[okey] = nb.pos

    def clear_tray(tg):
        t = tray()
        others = [o for o in robot.objects() if o is not t]
        cs = [(x * 0.025, y * 0.025) for x in range(-6, 7) for y in range(-8, 9)]
        c = max(cs, key=lambda c: min(dxy(c, o.pos) - rad(o) for o in others))
        try:
            robot.grasp(t)
            robot.place_at(c[0], c[1])
        except Exception:
            pass

    def put(target, xy):
        try:
            robot.place_on(target)
        except Exception:
            robot.place_at(xy[0], xy[1])

    def intray():
        t = tray()
        return any(in_tray(o, t) for o in bowls())

    def put_tray(pt):
        t = tray()
        ax, ay = t.size[0] / 2 - 0.06, max(t.size[1] / 2 - 0.06, 0.0)
        tries = [None] + [(t.pos[0] + fx * ax, t.pos[1] + fy * ay)
                          for fx, fy in ((0, 0), (0, -1), (-1, -1), (1, -1), (-1, 0), (1, 0))]
        for i, p in enumerate(tries):
            if i:
                if intray():
                    return
                b = min(bowls(), key=lambda o: dxy(o.pos, pt))
                try:
                    robot.grasp(b)
                except Exception:
                    return
            try:
                if p is None:
                    robot.place_on(t)
                else:
                    robot.place_at(p[0], p[1])
            except Exception:
                pass
            if intray():
                return

    wrong = False
    fails = 0
    pf = False
    tray_moved = False
    for _ in range(15):
        t = tray()
        r, l = pair()
        rin = in_tray(r, t)
        stacked = dxy(l.pos, r.pos) < 0.08 and l.pos[2] > r.pos[2]
        if rin and stacked:
            return
        want = "l" if (rin or in_tray(l, t) or stacked) else "r"
        other = "l" if want == "r" else "r"
        tg, ot = (l, r) if want == "l" else (r, l)
        if fails >= 1 and not tray_moved:
            if pf or dxy(t.pos, tg.pos) < rad(t) + rad(tg) + 0.05:
                clear_tray(tg)
            tray_moved = True
            fails = 0
            continue
        if fails >= 1 or wrong:
            steer(tg, ot, other)
            wrong = False
            fails = 0
            r, l = pair()
            tg, ot = (l, r) if want == "l" else (r, l)
        pt, po = tg.pos, ot.pos
        pre = [o.pos for o in bowls()]
        s0 = snap()
        try:
            robot.grasp(tg)
        except Exception:
            fails += 1
            continue
        if snap() == s0:
            # Observations are not updating: trust the primitives and finish open-loop.
            try:
                if want == "r":
                    put(t, t.pos)
                    robot.grasp(l)
                robot.place_on(r)
            except Exception:
                pass
            return
        bs = bowls()
        moved = [o for o in bs if min(d3(o, p) for p in pre) > 0.02]
        try:
            if len(moved) == 1:
                s = next(o for o in bs if o is not moved[0])
                if dxy(s.pos, po) > dxy(s.pos, pt):
                    robot.place_at(po[0], po[1])
                    wrong = True
                    continue
            if want == "r":
                put_tray(pt)
            elif rin:
                put(r, r.pos)
            else:
                robot.place_at(home_l[0], home_l[1])
        except Exception:
            pass
        bs = bowls()
        if all(min(d3(o, p) for p in pre) < 0.02 for o in bs):
            fails += 1
            pf = want == "r"
            continue
        so = min(bs, key=lambda o: dxy(o.pos, po))
        mo = next(o for o in bs if o is not so)
        trk[other], trk[want] = so.pos, mo.pos
