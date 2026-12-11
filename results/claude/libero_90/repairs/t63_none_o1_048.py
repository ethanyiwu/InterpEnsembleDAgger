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

    def moved(before, after):
        return [b for b in after
                if min(math.sqrt(sum((a - c) ** 2 for a, c in zip(b.pos, q)))
                       for q in before) > 0.02]

    def free(o, gap=0.07):
        keep = [k for k in robot.objects() if k is not o]
        cands = [(x * 0.05, y * 0.05) for x in range(-5, 5) for y in range(-6, 7)]
        good = [c for c in cands
                if all(dxy(c, k.pos) - rad(k) - rad(o) > gap for k in keep)]
        good.sort(key=lambda c: dxy(c, o.pos))
        return good

    def clear():
        for _ in range(4):
            bs, objs = bowls(), robot.objects()
            obs = [o for o in objs if o.category not in ("bowl", "tray")
                   and any(dxy(o.pos, b.pos) - rad(o) - rad(b) < 0.04 for b in bs)]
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

    bs = bowls()
    if len(bs) < 2:
        return
    clear()
    bs = bowls()
    l0 = max(bs, key=lambda o: o.pos[1])
    r0 = min(bs, key=lambda o: o.pos[1])
    pl, pr = l0.pos, r0.pos
    tray_fail = False

    t = tray()
    if not in_tray(l0, t) and not in_tray(r0, t) and not on(l0, r0) and not on(r0, l0):
        try:
            robot.grasp(r0)
            robot.place_on(t)
            bs2 = bowls()
            if not any(in_tray(b, t) for b in bs2):
                tray_fail = True
                raise Exception("tray placement failed")
            l1 = min(bs2, key=lambda o: dxy(o.pos, pl))
            r1 = min([o for o in bs2 if o is not l1],
                     key=lambda o: min(dxy(o.pos, pr), dxy(o.pos, t.pos)))
            pr = r1.pos
            robot.grasp(l1)
            robot.place_on(r1)
        except Exception:
            pass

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
        elif on(l, r):
            tray_fail = True
            src, dst = l, None
            opts = free(l)[:3] or [(l.pos[0] + 0.15, l.pos[1])]
        elif in_tray(r, t) or (fails // 2) % 2 == 1 and not in_tray(l, t):
            src, dst = l, r
            opts = [None, (r.pos[0], r.pos[1])]
        else:
            src = r
            dst = t
            spots.sort(key=lambda s: -dxy(s, l.pos))
            if tray_fail or in_tray(l, t):
                opts = spots + ([] if in_tray(l, t) else [None])
            else:
                opts = [None] + spots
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
        mv = moved(before, after)
        if not mv or (src is r and dst is t and not any(in_tray(b, t) for b in after)):
            if src is r and dst is t:
                tray_fail = True
            fails += 1
            if fails % 2 == 0:
                clear()
            if not mv:
                continue
        else:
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
