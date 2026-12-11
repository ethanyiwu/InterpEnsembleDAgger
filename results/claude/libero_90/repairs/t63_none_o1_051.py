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

    def free(o, gap=0.07):
        keep = [k for k in robot.objects() if k is not o]
        cands = [(x * 0.05, y * 0.05) for x in range(-5, 5) for y in range(-6, 7)]
        good = [c for c in cands
                if all(dxy(c, k.pos) - rad(k) - rad(o) > gap for k in keep)]
        good.sort(key=lambda c: dxy(c, o.pos))
        return good or [(o.pos[0] + 0.15, o.pos[1])]

    def clear(th=0.04):
        for _ in range(4):
            bs, objs = bowls(), robot.objects()
            obs = [o for o in objs if o.category not in ("bowl", "tray")
                   and any(dxy(o.pos, b.pos) - rad(o) - rad(b) < th for b in bs)]
            if not obs:
                return
            o = obs[0]
            good = free(o)
            try:
                robot.grasp(o)
            except Exception:
                continue
            for c in good[:5]:
                try:
                    robot.place_at(c[0], c[1])
                    break
                except Exception:
                    pass

    def ident(pr, pl):
        bs = bowls()
        r = min(bs, key=lambda o: d3(o, pr))
        l = min([o for o in bs if o is not r], key=lambda o: d3(o, pl))
        if dxy(r.pos, l.pos) < 0.06 and r.pos[2] > l.pos[2]:
            r, l = l, r
        return r, l

    def to_tray(t, k):
        if k % 4 == 0:
            robot.place_on(t)
        else:
            ox = [0.0, 0.06, -0.06][k % 4 - 1]
            robot.place_at(t.pos[0] + ox, t.pos[1])

    def snap():
        return sorted(tuple(round(v, 5) for v in b.pos) for b in bowls())

    bs = bowls()
    if len(bs) < 2:
        return
    clear()
    bs = bowls()
    pl = max(bs, key=lambda o: o.pos[1]).pos
    pr = min(bs, key=lambda o: o.pos[1]).pos

    fails = 0
    tray_tries = 0
    for _ in range(30):
        t = tray()
        r, l = ident(pr, pl)
        pr, pl = r.pos, l.pos
        if in_tray(r, t) and on(l, r):
            return
        dst, spots, kind = None, None, "move"
        if on(r, l):
            src = r
        elif on(l, r) or (in_tray(l, t) and not in_tray(r, t)):
            src = l
        elif not in_tray(r, t):
            if fails >= 2 and fails % 2 == 0 and dxy(l.pos, r.pos) - rad(l) - rad(r) < 0.05:
                src = l
            else:
                src, dst, kind = r, t, "tray"
        else:
            src, dst, kind = l, r, "stack"
        if dst is None:
            spots = free(src)
        other = l if src is r else r
        po, ps = other.pos, src.pos
        old = [b.pos for b in bowls()]
        before = snap()
        ok = True
        try:
            robot.grasp(src)
            if dst is None:
                c = spots[fails % min(3, len(spots))]
                robot.place_at(c[0], c[1])
            elif kind == "tray":
                k = tray_tries
                tray_tries += 1
                to_tray(t, k)
            else:
                robot.place_on(dst)
        except Exception:
            ok = False
        if ok and snap() == before and kind in ("tray", "stack"):
            # perception did not update; trust the successful primitive
            if kind == "stack":
                return
            for _ in range(3):
                try:
                    robot.grasp(l)
                    robot.place_on(r)
                    return
                except Exception:
                    pass
        bs = bowls()
        o2 = min(bs, key=lambda b: d3(b, po))
        rest = [b for b in bs if b is not o2]
        mv = [b for b in rest if min(d3(b, q) for q in old) > 0.02]
        s2 = mv[0] if mv else min(rest, key=lambda b: d3(b, ps))
        if src is r:
            pr, pl = s2.pos, o2.pos
        else:
            pl, pr = s2.pos, o2.pos
        t = tray()
        if kind == "tray":
            succ = in_tray(s2, t)
        elif kind == "stack":
            succ = on(s2, o2)
        else:
            succ = d3(s2, ps) > 0.02
        if ok and succ:
            fails = 0
        else:
            fails += 1
            if fails % 3 == 0:
                clear(0.1)
