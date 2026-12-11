def program(robot):
    def d2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def d3(a, b):
        return d2(a, b) + (a[2] - b[2]) ** 2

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

    def split(p):
        # (bowl that stayed near p, the other bowl)
        bl = bowls()
        f = min(bl, key=lambda o: d3(o.pos, p))
        m = next(o for o in bl if o is not f)
        return f, m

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
            act(R, robot.place_at, L.pos[0], L.pos[1] - 0.15)
            L, R = split(tuple(L.pos))
        lp0 = tuple(L.pos)
        for opt in [(robot.place_on, t), (robot.place_at, tx, ty)]:
            rp = tuple(R.pos)
            act(L, *opt)
            R, L = split(rp)
            if d3(L.pos, lp0) < 1e-6:
                # positions not refreshed: assume L is at tray center
                act(R, robot.place_at, tx, ty)
                return
            if in_tray(L):
                break

    lp = tuple(L.pos)
    for opt in [(robot.place_on, L), (robot.place_at, lp[0], lp[1]),
                (robot.place_on, L)]:
        act(R, *opt)
        L, R = split(lp)
        if on(R, L) and in_tray(R):
            break
