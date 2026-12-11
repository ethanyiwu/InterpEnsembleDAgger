def program(robot):
    def d2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    t = next(o for o in robot.objects() if o.category == "tray")
    tx, ty = t.pos[0], t.pos[1]

    def in_tray(o):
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

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    R, L = bs[0], bs[-1]
    if on(L, R):
        L, R = R, L

    fails = 0
    for _ in range(12):
        if on(R, L) and in_tray(L) and in_tray(R):
            return
        lp, rp = tuple(L.pos), tuple(R.pos)
        away = -0.15 if ty > lp[1] else 0.15
        if on(L, R):
            act(L, robot.place_at, rp[0], rp[1] + away)
            R, L = reid(rp)
        elif on(R, L) and not in_tray(L):
            if fails < 2:
                act(R, robot.place_at, lp[0], lp[1] + away)
                L, R = reid(lp)
            else:
                act(L, robot.place_on, t)
                L, R = reid(lp)
                if not on(R, L) and in_tray(R) and not in_tray(L):
                    L, R = R, L
                fails += 1
        elif not in_tray(L):
            if fails % 2 == 0:
                ok = act(L, robot.place_on, t)
            else:
                ok = act(L, robot.place_at, tx, ty)
            R, L = reid(rp)
            if not ok or not in_tray(L):
                fails += 1
        else:
            act(R, robot.place_on, L)
            L, R = reid(lp)
