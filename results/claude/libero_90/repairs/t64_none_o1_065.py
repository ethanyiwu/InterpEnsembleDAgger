def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d(p, q):
        return sum((a - b) ** 2 for a, b in zip(p, q))

    def in_tray(p):
        t = tray()
        return (abs(p[0] - t.pos[0]) < t.size[0] / 2 and
                abs(p[1] - t.pos[1]) < t.size[1] / 2)

    bs = bowls()
    st = {"L": max(bs, key=lambda o: o.pos[1]).pos,
          "R": min(bs, key=lambda o: o.pos[1]).pos}

    def get(k):
        return min(bowls(), key=lambda o: d(o.pos, st[k]))

    def act(k, place):
        other = "R" if k == "L" else "L"
        o = get(k)
        before = [b.pos for b in bowls()]
        try:
            robot.grasp(o)
            place()
        except PrimitiveError:
            pass
        cur = bowls()
        oth = min(cur, key=lambda b: d(b.pos, st[other]))
        new = [b for b in cur if b is not oth
               and all(d(b.pos, p) > 1e-6 for p in before)]
        if new:
            st[k] = max(new, key=lambda b: b.pos[2]).pos
        st[other] = oth.pos

    def done():
        l, r = get("L"), get("R")
        return (in_tray(l.pos) and in_tray(r.pos) and r.pos[2] > l.pos[2] + 0.005 and
                (l.pos[0] - r.pos[0]) ** 2 + (l.pos[1] - r.pos[1]) ** 2 < 0.05 ** 2)

    t0 = tray()
    cx, cy, sx, sy = t0.pos[0], t0.pos[1], t0.size[0], t0.size[1]
    side = 1 if st["L"][1] > cy else -1
    stage = (cx, cy + side * (sy / 2 + 0.08))
    for i in range(15):
        if done():
            return
        l = get("L")
        if in_tray(l.pos):
            act("R", lambda l=l: robot.place_on(l))
            continue
        s = i % 3
        if s == 0:
            act("L", lambda: robot.place_on(tray()))
        elif s == 1:
            act("L", lambda: robot.place_at(stage[0], stage[1]))
        else:
            act("L", lambda: robot.place_at(cx, cy))
