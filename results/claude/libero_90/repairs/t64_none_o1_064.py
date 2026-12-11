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

    t0 = tray()
    cx, cy, sx = t0.pos[0], t0.pos[1], t0.size[0]
    spots = [None, (cx, cy), (cx - sx / 4, cy), (cx + sx / 4, cy)]
    for i in range(12):
        l, r = get("L"), get("R")
        if in_tray(l.pos):
            if (in_tray(r.pos) and r.pos[2] > l.pos[2] + 0.005 and
                    (l.pos[0] - r.pos[0]) ** 2 + (l.pos[1] - r.pos[1]) ** 2 < 0.05 ** 2):
                return
            act("R", lambda l=l: robot.place_on(l))
        else:
            s = spots[i % 4]
            act("L", (lambda: robot.place_on(tray())) if s is None
                else (lambda s=s: robot.place_at(s[0], s[1])))
