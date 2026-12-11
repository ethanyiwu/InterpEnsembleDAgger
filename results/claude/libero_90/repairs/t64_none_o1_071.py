def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d(p, q):
        return sum((a - b) ** 2 for a, b in zip(p, q))

    def xy(p, q):
        return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2

    def in_tray(p, m=0.0):
        t = tray()
        return (abs(p[0] - t.pos[0]) < t.size[0] / 2 + m and
                abs(p[1] - t.pos[1]) < t.size[1] / 2 + m)

    bs = bowls()
    st = {"L": max(bs, key=lambda o: o.pos[1]).pos,
          "R": min(bs, key=lambda o: o.pos[1]).pos}

    def stacked():
        cur = bowls()
        if len(cur) < 2:
            return False
        a, b = cur[0], cur[1]
        return xy(a.pos, b.pos) < 0.06 ** 2 and abs(a.pos[2] - b.pos[2]) > 0.005

    def refresh(moved):
        cur = bowls()
        if stacked():
            st["L"] = min(cur, key=lambda b: b.pos[2]).pos
            st["R"] = max(cur, key=lambda b: b.pos[2]).pos
            return
        other = "R" if moved == "L" else "L"
        oth = min(cur, key=lambda b: d(b.pos, st[other]))
        rest = [b for b in cur if b is not oth]
        if rest:
            st[moved] = max(rest, key=lambda b: b.pos[2]).pos
        st[other] = oth.pos

    def get(k):
        return min(bowls(), key=lambda o: d(o.pos, st[k]))

    def act(k, place):
        try:
            robot.grasp(get(k))
            place()
        except PrimitiveError:
            pass
        refresh(k)

    def done():
        l, r = get("L"), get("R")
        return (l is not r and in_tray(l.pos) and in_tray(r.pos) and
                r.pos[2] > l.pos[2] + 0.005 and xy(l.pos, r.pos) < 0.06 ** 2)

    t0 = tray()
    cx, cy = t0.pos[0], t0.pos[1]
    hx = max(0.0, t0.size[0] / 2 - 0.06)

    def tray_opt(n):
        opts = [lambda: robot.place_on(tray()),
                lambda: robot.place_at(cx, cy),
                lambda: robot.place_at(cx - hx, cy),
                lambda: robot.place_at(cx + hx, cy)]
        return opts[n % 4]

    for i in range(30):
        if done():
            return
        l, r = get("L"), get("R")
        mode = (i // 6) % 3
        if in_tray(l.pos):
            if i % 3 == 2:
                act("R", lambda l=l: robot.place_at(l.pos[0], l.pos[1]))
            else:
                act("R", lambda l=l: robot.place_on(l))
        elif mode == 0:
            act("L", tray_opt(i))
        elif mode == 1:
            if not stacked():
                act("R", lambda l=l: robot.place_on(l))
            else:
                act("L", tray_opt(i))
        else:
            if not in_tray(r.pos):
                act("R", lambda: robot.place_at(cx + hx, cy))
            else:
                act("L", lambda: robot.place_at(cx - hx, cy))
