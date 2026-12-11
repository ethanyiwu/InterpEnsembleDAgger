def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def snap():
        return tuple(sorted(tuple(o.pos) for o in robot.objects()))

    def dxy(p, q):
        return math.hypot(p[0] - q[0], p[1] - q[1])

    def near(p, excl=None):
        return min((o for o in bowls() if o is not excl),
                   key=lambda o: dxy(o.pos, p) + abs(o.pos[2] - p[2]))

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.02 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.02)

    bs = bowls()
    if len(bs) < 2:
        return
    L = max(bs, key=lambda o: o.pos[1]).pos
    R = min(bs, key=lambda o: o.pos[1]).pos

    # Step 1: put the right bowl into the tray (left bowl stays put).
    for _ in range(4):
        t = tray()
        l = near(L)
        r = near(R, excl=l)
        if in_tray(r, t):
            break
        s0 = snap()
        try:
            robot.grasp(r)
        except Exception:
            continue
        try:
            robot.place_on(t)
        except Exception:
            try:
                robot.place_at(t.pos[0], t.pos[1])
            except Exception:
                pass
        if snap() == s0:
            break
        l = near(L)
        R = near(t.pos, excl=l).pos
    l = near(L)
    R = near(R, excl=l).pos

    # Step 2: stack the left bowl on the right bowl (now in the tray).
    for _ in range(4):
        r = near(R)
        l = next(o for o in bowls() if o is not r)
        if dxy(l.pos, r.pos) < 0.08 and l.pos[2] > r.pos[2]:
            return
        s0 = snap()
        try:
            robot.grasp(l)
        except Exception:
            continue
        try:
            robot.place_on(r)
        except Exception:
            try:
                robot.place_at(r.pos[0], r.pos[1])
            except Exception:
                pass
        if snap() == s0:
            return
