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

    bs = bowls()
    if len(bs) < 2:
        return
    trk = {"l": max(bs, key=lambda o: o.pos[1]).pos,
           "r": min(bs, key=lambda o: o.pos[1]).pos}
    other = {"l": "r", "r": "l"}

    def pair():
        bs = bowls()
        return min(((x, y) for x in bs for y in bs if x is not y),
                   key=lambda p: d3(p[0], trk["r"]) + d3(p[1], trk["l"]))

    def get(k):
        r, l = pair()
        return r if k == "r" else l

    def held():
        g = robot.gripper_pos()
        bs = bowls()
        h = min(bs, key=lambda o: d3(o, g))
        s = next(o for o in bs if o is not h)
        return h, ("l" if d3(s, trk["r"]) < d3(s, trk["l"]) else "r")

    def sync(m):
        sk = other[m]
        bs = bowls()
        s = min(bs, key=lambda o: d3(o, trk[sk]))
        mo = next(o for o in bs if o is not s)
        trk[sk], trk[m] = s.pos, mo.pos

    def steer(k):
        # move a unique helper object next to the target so the gripper ends up near it
        tg = get(k)
        hs = [o for o in robot.objects() if o.category not in ("bowl", "tray")]
        if not hs:
            return
        h = min(hs, key=lambda o: dxy(o.pos, tg.pos))
        others = [o for o in robot.objects() if o is not h and o is not tg]
        d = rad(tg) + rad(h) + 0.03
        cs = [(tg.pos[0] + d * math.cos(i * math.pi / 6), tg.pos[1] + d * math.sin(i * math.pi / 6))
              for i in range(12)]
        cs = [c for c in cs if abs(c[0]) < 0.25 and abs(c[1]) < 0.3] or cs
        c = max(cs, key=lambda c: min(dxy(c, o.pos) - rad(o) for o in others))
        try:
            robot.grasp(h)
            robot.place_at(c[0], c[1])
        except Exception:
            pass

    def spot(o, ref, ok):
        others = [k for k in robot.objects() if k is not o]
        cands = [(x * 0.05, y * 0.05) for x in range(-5, 5) for y in range(-6, 7)]
        good = [c for c in cands if ok(c) and
                all(dxy(c, k.pos) - rad(k) - rad(o) > 0.07 for k in others)]
        return min(good, key=lambda c: dxy(c, ref)) if good else (ref[0] + 0.15, ref[1])

    mix = False
    n = {"l": 0, "r": 0, "c": 0}
    for _ in range(40):
        t = tray()
        r, l = pair()
        rin = in_tray(r, t)
        st = dxy(l.pos, r.pos) < 0.08
        if rin and st and l.pos[2] > r.pos[2]:
            return
        blocked = (segd(l.pos, r.pos, t.pos) < rad(l) + rad(r) + 0.03 or
                   dxy(l.pos, r.pos) < rad(l) + rad(r) + 0.04)
        if (rin or in_tray(l, t) or (st and l.pos[2] > r.pos[2]) or
                (not st and blocked and n["c"] < 2)):
            want = "l"
        else:
            want = "r"
        if mix:
            g = robot.gripper_pos()
            tg, ot = (r, l) if want == "r" else (l, r)
            if d3(ot, g) < d3(tg, g):
                steer(want)
        try:
            robot.grasp(get(want))
        except Exception:
            continue
        ho, h = held()
        if h != want:
            mix = True
        try:
            if h == "r":
                k = n["r"]
                n["r"] += 1
                t = tray()
                if k % 3 == 2:
                    robot.place_at(t.pos[0], t.pos[1])
                else:
                    try:
                        robot.place_on(t)
                    except Exception:
                        robot.place_at(t.pos[0], t.pos[1])
            elif rin:
                k = n["l"]
                n["l"] += 1
                ro = min([b for b in bowls() if b is not ho], key=lambda o: d3(o, trk["r"]))
                if k % 3 == 2:
                    robot.place_at(ro.pos[0], ro.pos[1])
                else:
                    try:
                        robot.place_on(ro)
                    except Exception:
                        robot.place_at(ro.pos[0], ro.pos[1])
            else:
                n["c"] += 1
                rp, tp = trk["r"], tray().pos
                m = 2 * rad(ho) + 0.05
                c = spot(ho, trk["l"], lambda c: segd(c, rp, tp) > m and
                         not (abs(c[0] - tp[0]) < t.size[0] / 2 + 0.08 and
                              abs(c[1] - tp[1]) < t.size[1] / 2 + 0.08))
                robot.place_at(c[0], c[1])
        except Exception:
            pass
        sync(h)
