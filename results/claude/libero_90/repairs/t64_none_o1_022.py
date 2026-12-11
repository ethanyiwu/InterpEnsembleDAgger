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

    def act(obj, opts):
        for fn, *args in opts:
            try:
                robot.grasp(obj)
                fn(*args)
                return True
            except PrimitiveError:
                continue
        return False

    def ident(rp):
        bl = bowls()
        R = min(bl, key=lambda o: d2(o.pos, rp))
        L = max([o for o in bl if o is not R], key=lambda o: -d2(o.pos, R.pos))
        return L, R

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    R, L = bs[0], bs[-1]          # right = smallest y
    if on(L, R):
        L, R = R, L
    if on(R, L) and in_tray(L) and in_tray(R):
        return

    t = tray()
    tx, ty = t.pos[0], t.pos[1]

    if not in_tray(L):
        if on(R, L):
            # never carry a stack: take the right bowl off first
            spot = (L.pos[0], L.pos[1] - 0.15)
            act(R, [(robot.place_at, spot[0], spot[1])])
            rp = spot
        else:
            rp = tuple(R.pos)
        lp0 = tuple(L.pos)
        act(L, [(robot.place_on, t), (robot.place_at, tx, ty)])
        L, R = ident(rp)
        stale = d2(L.pos, lp0) < 1e-6
    else:
        stale = False

    if stale:
        act(R, [(robot.place_at, tx, ty)])
    else:
        act(R, [(robot.place_on, L), (robot.place_at, L.pos[0], L.pos[1])])
