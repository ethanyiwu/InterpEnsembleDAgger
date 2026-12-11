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
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.02 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.02)

    def on(a, b):
        return dxy(a.pos, b.pos) < 0.06 and a.pos[2] > b.pos[2] + 0.005

    bs = bowls()
    if len(bs) < 2:
        return
    pl = max(bs, key=lambda o: o.pos[1]).pos
    pr = min(bs, key=lambda o: o.pos[1]).pos
    fails = 0
    cleared = 0

    for _ in range(40):
        t = tray()
        r = min(bowls(), key=lambda o: d3(o.pos, pr))
        l = min([o for o in bowls() if d3(o.pos, r.pos) > 0.005],
                key=lambda o: d3(o.pos, pl))
        pr, pl = r.pos, l.pos
        if in_tray(r, t) and on(l, r):
            return
        v = (fails // 3) % 2
        ox = max(0.0, t.size[0] / 2 - 0.06)
        spots = [(t.pos[0] + d, t.pos[1]) for d in (0.0, -ox, ox)]
        if in_tray(r, t) and not on(r, l):
            src, dst = l, r
            opts = [None, (r.pos[0], r.pos[1])]
        elif on(l, r) and v == 0:
            src, dst = r, t
            opts = [None] + spots
        elif v == 1 and not on(l, r) and not on(r, l) and not in_tray(l, t):
            src, dst = l, r
            opts = [None, (r.pos[0], r.pos[1])]
        else:
            src = l if on(l, r) else r
            other = r if src is l else l
            dst = t
            if in_tray(other, t):
                spots.sort(key=lambda s: -dxy(s, other.pos))
                opts = spots
            else:
                opts = [None] + spots
        is_r = src is r
        before = [o.pos for o in bowls()]
        try:
            robot.grasp(src)
        except Exception:
            fails += 1
            continue
        o = opts[fails % len(opts)]
        tgt = (dst.pos[0], dst.pos[1]) if o is None else o
        try:
            if o is None:
                robot.place_on(dst)
            else:
                robot.place_at(o[0], o[1])
        except Exception:
            try:
                robot.place_at(tgt[0], tgt[1])
            except Exception:
                pass
        mv = [b for b in bowls() if min(d3(b.pos, q) for q in before) > 0.02]
        if mv:
            fails = 0
            if is_r and len(mv) > 1:
                mv.sort(key=lambda b: b.pos[2])
                pr, pl = mv[0].pos, mv[-1].pos
                continue
            p = min(mv, key=lambda b: (round(dxy(b.pos, tgt), 2), -b.pos[2])).pos
            if is_r:
                pr = p
            else:
                pl = p
            continue
        fails += 1
        if dst is t and fails % 4 == 0 and cleared < 3:
            cl = sorted([c for c in robot.objects()
                         if c.category not in ("tray", "bowl")
                         and dxy(c.pos, src.pos) < 0.2 and not in_tray(c, t)],
                        key=lambda c: dxy(c.pos, src.pos))
            if cl:
                c = cl[cleared % len(cl)]
                cleared += 1
                vx, vy = c.pos[0] - src.pos[0], c.pos[1] - src.pos[1]
                n = math.hypot(vx, vy) or 1.0
                try:
                    robot.grasp(c)
                    robot.place_at(c.pos[0] + vx / n * 0.1, c.pos[1] + vy / n * 0.1)
                except Exception:
                    pass
