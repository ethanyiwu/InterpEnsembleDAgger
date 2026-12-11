def program(robot):
    def d2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def scene():
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        return tray, [o for o in objs if o.category == "bowl"]

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def stacked(a, b):
        r = max(b.size[0], b.size[1]) / 2
        return d2(a.pos, b.pos) < r * r and a.pos[2] > b.pos[2] - 0.002

    def gap(o, c):
        gx = abs(o.pos[0] - c.pos[0]) - (c.size[0] + o.size[0]) / 2
        gy = abs(o.pos[1] - c.pos[1]) - (c.size[1] + o.size[1]) / 2
        return max(gx, gy)

    def pick(o):
        for _ in range(2):
            try:
                robot.grasp(o)
                return True
            except PrimitiveError:
                pass
        return False

    def clear(tray, bs):
        for o in robot.objects():
            if o.category in ("bowl", "tray") or in_tray(o, tray):
                continue
            if min([gap(o, tray)] + [gap(o, b) for b in bs]) > 0.05:
                continue

            def score(p):
                s = min([math.sqrt(d2(p, b.pos)) - 0.09 for b in bs] + [1])
                g = max(abs(p[0] - tray.pos[0]) - tray.size[0] / 2,
                        abs(p[1] - tray.pos[1]) - tray.size[1] / 2)
                w = min(0.27 - abs(p[0]), 0.27 - abs(p[1]))
                return min(s, g - 0.05, w)

            cands = [(o.pos[0] + 0.14 * math.cos(k * math.pi / 4),
                      o.pos[1] + 0.14 * math.sin(k * math.pi / 4)) for k in range(8)]
            best = max(cands, key=score)
            if score(best) <= score(o.pos) + 0.01:
                continue
            if pick(o):
                robot.place_at(*best)

    tray, bs = scene()
    if not bs:
        return
    bs = sorted(bs, key=lambda o: o.pos[1])
    if len(bs) < 2:
        if not in_tray(bs[0], tray) and pick(bs[0]):
            robot.place_on(tray)
        return
    Lp = bs[-1].pos

    pr = next(((a, b) for a in bs for b in bs
               if a is not b and stacked(a, b) and a.pos[2] >= b.pos[2]), None)
    if pr:
        a, b = pr
        if in_tray(b, tray):
            return
        top_left = a.pos[1] > b.pos[1]
        if not pick(a):
            return
        dy = -0.15 if tray.pos[1] > b.pos[1] else 0.15
        robot.place_at(b.pos[0], b.pos[1] + dy)
        Lp = (b.pos[0], b.pos[1] + dy) if top_left else b.pos

    tray, bs = scene()
    clear(tray, bs)

    moved = False
    for _ in range(5):
        tray, bs = scene()
        ins = [o for o in bs if in_tray(o, tray)]
        if any(a is not b and stacked(a, b) and a.pos[2] > b.pos[2] + 0.005
               for a in ins for b in ins):
            return
        if not ins:
            L = min(bs, key=lambda o: d2(o.pos, Lp))
            if moved and pick(L):
                # Bring the left bowl closer to the center before retrying.
                nx = L.pos[0] * 0.5 + tray.pos[0] * 0.5
                ny = max(L.pos[1] - 0.1, tray.pos[1] + tray.size[1] / 2 + 0.08)
                robot.place_at(nx, ny)
                Lp = (nx, ny)
                tray, bs = scene()
                L = min(bs, key=lambda o: d2(o.pos, Lp))
            moved = True
            if pick(L):
                robot.place_on(tray)
            continue
        base = min(ins, key=lambda o: d2(o.pos, tray.pos))
        others = [o for o in bs if o is not base]
        if not others:
            return
        top = min(others, key=lambda o: d2(o.pos, base.pos))
        if pick(top):
            robot.place_on(base)
