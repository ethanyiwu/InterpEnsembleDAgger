def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d(p, q):
        return sum((a - b) ** 2 for a, b in zip(p, q))

    def in_tray(p, m=0.0):
        t = tray()
        return (abs(p[0] - t.pos[0]) < t.size[0] / 2 + m and
                abs(p[1] - t.pos[1]) < t.size[1] / 2 + m)

    bs = bowls()
    st = {"L": max(bs, key=lambda o: o.pos[1]).pos,
          "R": min(bs, key=lambda o: o.pos[1]).pos}

    def get(k):
        return min(bowls(), key=lambda o: d(o.pos, st[k]))

    def act(k, place):
        other = "R" if k == "L" else "L"
        o = get(k)
        try:
            robot.grasp(o)
            place()
        except PrimitiveError:
            pass
        cur = bowls()
        oth = min(cur, key=lambda b: d(b.pos, st[other]))
        rest = [b for b in cur if b is not oth]
        if rest:
            st[k] = max(rest, key=lambda b: b.pos[2]).pos
        st[other] = oth.pos

    def free_spot(k):
        me = get(k)
        others = [o for o in robot.objects() if o is not me and o.category != "tray"]
        best, bs_ = None, -1
        for x in (-0.15, -0.075, 0.0, 0.075, 0.15):
            for y in (-0.25, -0.15, -0.05, 0.05, 0.15, 0.25):
                if in_tray((x, y), 0.07):
                    continue
                s = min([d((x, y), o.pos[:2]) for o in others] or [1.0])
                if s > bs_:
                    best, bs_ = (x, y), s
        return best

    def done():
        l, r = get("L"), get("R")
        return (in_tray(l.pos) and in_tray(r.pos) and r.pos[2] > l.pos[2] + 0.005 and
                (l.pos[0] - r.pos[0]) ** 2 + (l.pos[1] - r.pos[1]) ** 2 < 0.05 ** 2)

    t0 = tray()
    cx, cy, sx, sy = t0.pos[0], t0.pos[1], t0.size[0], t0.size[1]
    side = 1 if st["L"][1] > cy else -1
    stage = (cx, cy + side * (sy / 2 + 0.08))
    for i in range(20):
        if done():
            return
        l = get("L")
        if in_tray(l.pos):
            act("R", lambda l=l: robot.place_on(l))
            continue
        s = i % 4
        if s == 0:
            act("L", lambda: robot.place_on(tray()))
        elif s == 1:
            act("L", lambda: robot.place_at(cx, cy))
        elif s == 2:
            p = free_spot("R")
            act("R", lambda p=p: robot.place_at(p[0], p[1]))
        else:
            act("L", lambda: robot.place_at(stage[0], stage[1]))
