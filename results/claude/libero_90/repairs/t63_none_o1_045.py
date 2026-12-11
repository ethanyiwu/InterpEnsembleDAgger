def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def dxy(p, q):
        return math.hypot(p[0] - q[0], p[1] - q[1])

    def rad(o):
        return max(o.size[0], o.size[1]) / 2

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.02 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.02)

    def on(a, b):
        return dxy(a.pos, b.pos) < 0.06 and a.pos[2] > b.pos[2] + 0.005

    def clear():
        for _ in range(4):
            bs, objs = bowls(), robot.objects()
            obs = [o for o in objs if o.category not in ("bowl", "tray")
                   and any(dxy(o.pos, b.pos) - rad(o) - rad(b) < 0.04 for b in bs)]
            if not obs:
                return
            o = obs[0]
            keep = [k for k in objs if k is not o]
            cands = [(x * 0.05, y * 0.05) for x in range(-5, 5) for y in range(-6, 7)]
            good = [c for c in cands
                    if all(dxy(c, k.pos) - rad(k) - rad(o) > 0.07 for k in keep)]
            good.sort(key=lambda c: dxy(c, o.pos))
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

    bs = bowls()
    if len(bs) < 2:
        return
    clear()
    bs = bowls()
    pl = max(bs, key=lambda o: o.pos[1]).pos
    pr = min(bs, key=lambda o: o.pos[1]).pos

    def ident():
        bs = bowls()
        r = min(bs, key=lambda o: dxy(o.pos, pr) + abs(o.pos[2] - pr[2]))
        rest = [o for o in bs if o is not r]
        l = min(rest, key=lambda o: dxy(o.pos, pl) + abs(o.pos[2] - pl[2]))
        if dxy(r.pos, l.pos) < 0.06 and r.pos[2] > l.pos[2]:
            r, l = l, r
        return r, l

    fails = 0
    for _ in range(40):
        t = tray()
        r, l = ident()
        pr, pl = r.pos, l.pos
        if in_tray(r, t) and on(l, r):
            return
        ox = max(0.0, t.size[0] / 2 - 0.06)
        spots = [(t.pos[0] + d, t.pos[1]) for d in (0.0, -ox, ox)]
        if on(r, l):
            src, dst = r, None
            opts = [(l.pos[0] + 0.15, l.pos[1]), (l.pos[0] - 0.15, l.pos[1])]
        elif in_tray(r, t) or (fails // 2) % 2 == 1 and not in_tray(l, t):
            src, dst = l, r
            opts = [None, (r.pos[0], r.pos[1])]
        else:
            src = r
            dst = t
            spots.sort(key=lambda s: -dxy(s, l.pos))
            opts = ([] if in_tray(l, t) else [None]) + spots
        before = [(o.pos[0], o.pos[1], o.pos[2]) for o in bowls()]
        try:
            robot.grasp(src)
        except Exception:
            fails += 1
            if fails % 2 == 0:
                clear()
            continue
        o = opts[fails % len(opts)]
        try:
            if o is None:
                robot.place_on(dst)
            else:
                robot.place_at(o[0], o[1])
        except Exception:
            try:
                tg = o if o is not None else (dst.pos[0], dst.pos[1])
                robot.place_at(tg[0], tg[1])
            except Exception:
                pass
        after = bowls()
        mv = [b for b in after
              if min(math.sqrt(sum((a - c) ** 2 for a, c in zip(b.pos, q)))
                     for q in before) > 0.02]
        if not mv:
            fails += 1
            if fails % 2 == 0:
                clear()
            continue
        fails = 0
        if len(mv) == 1:
            stay = min([b for b in after if b is not mv[0]],
                       key=lambda b: dxy(b.pos, pl if src is r else pr))
            if src is r:
                pr, pl = mv[0].pos, stay.pos
            else:
                pl, pr = mv[0].pos, stay.pos
        else:
            mv.sort(key=lambda b: b.pos[2])
            pr, pl = mv[0].pos, mv[-1].pos
