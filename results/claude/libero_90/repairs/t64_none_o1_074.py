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
    home_r = st["R"]
    mode = {"sf": False, "fails": 0}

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
        st[other] = oth.pos
        if rest:
            st[moved] = rest[0].pos

    def get(k):
        return min(bowls(), key=lambda o: d(o.pos, st[k]))

    def clear(p):
        for o in robot.objects():
            if o.category in ("bowl", "tray") or xy(o.pos, p) > 0.15 ** 2:
                continue
            base = math.atan2(o.pos[1] - p[1], o.pos[0] - p[0])
            for k in (0, 1, -1, 2, -2, 3, -3):
                a = base + 0.6 * k
                q = (p[0] + 0.17 * math.cos(a), p[1] + 0.17 * math.sin(a))
                if in_tray(q, 0.06) or any(xy(b.pos, q) < 0.1 ** 2 for b in bowls()):
                    continue
                try:
                    robot.grasp(o)
                    robot.place_at(q[0], q[1])
                except PrimitiveError:
                    pass
                break

    def act(k, place):
        o = get(k)
        p0 = o.pos
        try:
            robot.grasp(o)
            place()
        except PrimitiveError:
            pass
        refresh(k)
        if any(d(b.pos, p0) < 1e-5 for b in bowls()):
            clear(p0)
            return False
        return True

    def done():
        l, r = get("L"), get("R")
        return (l is not r and in_tray(l.pos) and in_tray(r.pos) and
                r.pos[2] > l.pos[2] + 0.005 and xy(l.pos, r.pos) < 0.06 ** 2)

    t0 = tray()
    cx, cy = t0.pos[0], t0.pos[1]
    hx = max(0.0, t0.size[0] / 2 - 0.06)
    tray_opts = [lambda: robot.place_on(tray()),
                 lambda: robot.place_at(cx, cy),
                 lambda: robot.place_at(cx - hx, cy),
                 lambda: robot.place_at(cx + hx, cy)]

    for i in range(30):
        if done():
            return
        l, r = get("L"), get("R")
        if stacked() and not in_tray(l.pos):
            if mode["sf"]:
                act("L", tray_opts[i % len(tray_opts)])
            else:
                act("R", lambda: robot.place_at(home_r[0], home_r[1]))
        elif not in_tray(l.pos):
            if mode["sf"] and not in_tray(r.pos):
                if i % 3 == 2:
                    act("R", lambda l=l: robot.place_at(l.pos[0], l.pos[1]))
                else:
                    act("R", lambda l=l: robot.place_on(l))
                continue
            if in_tray(r.pos):
                opts = [lambda: robot.place_at(cx - hx, cy),
                        lambda: robot.place_at(cx + hx, cy)]
            else:
                opts = tray_opts
            if not act("L", opts[i % len(opts)]):
                mode["fails"] += 1
                if mode["fails"] >= 3:
                    mode["sf"] = True
        else:
            if i % 3 == 2:
                act("R", lambda l=l: robot.place_at(l.pos[0], l.pos[1]))
            else:
                act("R", lambda l=l: robot.place_on(l))
