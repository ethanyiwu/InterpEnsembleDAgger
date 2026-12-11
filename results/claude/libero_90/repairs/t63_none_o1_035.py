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
        return dxy(a.pos, b.pos) < 0.06 and a.pos[2] > b.pos[2] - 0.002

    def find(p, ex=None):
        return min([o for o in bowls() if o is not ex], key=lambda o: d3(o.pos, p))

    bs = bowls()
    if len(bs) < 2:
        return
    pl = max(bs, key=lambda o: o.pos[1]).pos
    pr = min(bs, key=lambda o: o.pos[1]).pos
    fails = 0
    offs = [(0, 0), (0.04, 0), (-0.04, 0), (0, 0.03), (0, -0.03)]

    for _ in range(30):
        t = tray()
        l = find(pl)
        r = find(pr, l)
        pl, pr = l.pos, r.pos
        stacked = on(l, r)
        if stacked and in_tray(l, t) and in_tray(r, t):
            return
        if stacked or (not in_tray(r, t) and fails < 3):
            src, dst = r, t
        else:
            src, dst = l, r
        before = [o.pos for o in bowls()]
        try:
            robot.grasp(src)
        except Exception:
            continue
        try:
            if dst is t and fails % 2 == 1:
                ox, oy = offs[(fails // 2) % len(offs)]
                robot.place_at(t.pos[0] + ox, t.pos[1] + oy)
            else:
                robot.place_on(dst)
        except Exception:
            try:
                robot.place_at(dst.pos[0], dst.pos[1])
            except Exception:
                pass
        mv = sorted([o for o in bowls()
                     if min(d3(o.pos, q) for q in before) > 0.02],
                    key=lambda o: o.pos[2])
        if not mv:
            if dst is t:
                fails += 1
            continue
        if src is l:
            pl = mv[-1].pos
        else:
            pr = mv[0].pos
            if stacked and len(mv) > 1:
                pl = mv[-1].pos
