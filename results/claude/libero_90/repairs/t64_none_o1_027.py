def program(robot):
    def d2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o):
        t = tray()
        return all(abs(o.pos[i] - t.pos[i]) < t.size[i] / 2 for i in (0, 1))

    def on(a, b):
        r = max(b.size[0], b.size[1]) / 2
        return d2(a.pos, b.pos) < r * r and a.pos[2] > b.pos[2] + 0.003

    def act(obj, fn, *args):
        try:
            robot.grasp(obj)
            fn(*args)
            return True
        except PrimitiveError:
            return False

    def reid(p):
        a, b = bowls()
        if on(b, a):
            return a, b
        if on(a, b):
            return b, a
        f = min((a, b), key=lambda o: d2(o.pos, p))
        return f, (b if f is a else a)

    def to_tray(o, k):
        t = tray()
        if k % 4 == 0:
            return act(o, robot.place_on, t)
        dx = (0, 0, -t.size[0] / 4, t.size[0] / 4)[k % 4]
        return act(o, robot.place_at, t.pos[0] + dx, t.pos[1])

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    R, L = bs[0], bs[-1]
    if on(L, R):
        L, R = R, L

    fails = 0
    for _ in range(16):
        if on(R, L) and in_tray(L):
            return
        lp, rp = tuple(L.pos), tuple(R.pos)
        ty = tray().pos[1]
        if on(L, R):
            act(L, robot.place_at, rp[0], rp[1] + (-0.15 if ty > rp[1] else 0.15))
            R, L = reid(rp)
        elif in_tray(L):
            act(R, robot.place_on, L)
            L, R = reid(lp)
        elif on(R, L) and fails >= 2:
            to_tray(L, fails)
            L, R = reid(lp)
            if not on(R, L) and in_tray(R) and not in_tray(L):
                L, R = R, L
            fails += 1
        elif on(R, L):
            act(R, robot.place_at, lp[0], lp[1] + (-0.15 if ty > lp[1] else 0.15))
            L, R = reid(lp)
        elif fails >= 2:
            act(R, robot.place_on, L)
            L, R = reid(lp)
        else:
            ok = to_tray(L, fails)
            R, L = reid(rp)
            if not ok or not in_tray(L):
                fails += 1
