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
        h = max(t.size[0], t.size[1]) / 2
        return abs(o.pos[0] - t.pos[0]) < h and abs(o.pos[1] - t.pos[1]) < h

    def on(a, b):
        r = max(b.size[0], b.size[1]) / 2
        return d2(a.pos, b.pos) < r * r and a.pos[2] > b.pos[2] + 0.003

    def act(obj, fn, *args):
        try:
            robot.grasp(obj)
            fn(*args)
        except PrimitiveError:
            pass

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    pos = {"R": tuple(bs[0].pos), "L": tuple(bs[-1].pos)}  # right = smallest y

    def ident():
        bl = bowls()
        L = min(bl, key=lambda o: d3(o.pos, pos["L"]))
        R = min([o for o in bl if o is not L], key=lambda o: d3(o.pos, pos["R"]))
        if on(L, R):
            L, R = R, L
        return L, R

    for i in range(12):
        L, R = ident()
        if on(R, L) and in_tray(L) and in_tray(R):
            return
        t = tray()
        if not in_tray(L):
            # Put the left bowl into the tray first.
            mover, other, k, ok, tp = L, R, "L", "R", tuple(t.pos)
            if i % 2 == 0:
                act(L, robot.place_on, t)
            else:
                act(L, robot.place_at, t.pos[0], t.pos[1])
        else:
            # Stack the right bowl onto the left bowl (now in the tray).
            mover, other, k, ok, tp = R, L, "R", "L", tuple(L.pos)
            act(R, robot.place_on, L)
        mp, op = tuple(mover.pos), tuple(other.pos)
        bl = bowls()
        o2 = min(bl, key=lambda o: d3(o.pos, op))
        m2 = min([o for o in bl if o is not o2],
                 key=lambda o: min(d2(o.pos, tp), d3(o.pos, mp)))
        pos[k], pos[ok] = tuple(m2.pos), tuple(o2.pos)
