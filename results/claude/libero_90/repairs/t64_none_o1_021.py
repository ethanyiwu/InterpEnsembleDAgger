def program(robot):
    def d2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def d3(a, b):
        return d2(a, b) + (a[2] - b[2]) ** 2

    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def snap():
        return sorted(tuple(o.pos) for o in robot.objects())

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

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    pos = {"R": tuple(bs[0].pos), "L": tuple(bs[-1].pos)}  # right = smallest y
    R0 = pos["R"]

    def ident():
        bl = bowls()
        L = min(bl, key=lambda o: d3(o.pos, pos["L"]))
        R = min([o for o in bl if o is not L], key=lambda o: d3(o.pos, pos["R"]))
        if on(L, R):
            L, R = R, L
        return L, R

    tries = {"L": 0, "R": 0, "U": 0}
    for i in range(30):
        L, R = ident()
        if on(R, L) and in_tray(L) and in_tray(R):
            return
        t = tray()
        tx, ty = t.pos[0], t.pos[1]
        hx = max(t.size[0] / 2 - L.size[0] / 2 - 0.005, 0)
        hy = max(t.size[1] / 2 - L.size[1] / 2 - 0.005, 0)
        sx = 1 if L.pos[0] > tx else -1
        sy = 1 if L.pos[1] > ty else -1
        if not in_tray(L):
            if on(R, L):
                # never carry a stack: take the right bowl off first
                if d2(R0, L.pos) > 0.01:
                    spot = (R0[0], R0[1])
                else:
                    spot = (L.pos[0], L.pos[1] - 0.15)
                mover, other, k, pk, ok = R, L, "U", "R", "L"
                opts = [(robot.place_at, spot[0], spot[1])]
            else:
                mover, other, k, pk, ok = L, R, "L", "L", "R"
                opts = [(robot.place_on, t), (robot.place_at, tx, ty),
                        (robot.place_at, tx, ty + sy * hy),
                        (robot.place_at, tx + sx * hx, ty),
                        (robot.place_at, tx - sx * hx, ty),
                        (robot.place_at, tx, ty - sy * hy)]
        else:
            mover, other, k, pk, ok = R, L, "R", "R", "L"
            opts = [(robot.place_on, L), (robot.place_at, L.pos[0], L.pos[1])]
        fn, *args = opts[tries[k] % len(opts)]
        tp = (args[0].pos[0], args[0].pos[1]) if len(args) == 1 else tuple(args)
        mp, op = tuple(mover.pos), tuple(other.pos)
        before = snap()
        done = act(mover, fn, *args)
        if done and snap() == before:
            # perception is not updating: L's stored pose is stale, so target
            # the coordinates where L was actually put
            if k == "L":
                act(R, robot.place_at, tp[0], tp[1])
            elif k == "U":
                act(L, robot.place_on, t)
                act(R, robot.place_at, tx, ty)
            return
        bl = bowls()
        o2 = min(bl, key=lambda o: d3(o.pos, op))
        m2 = min([o for o in bl if o is not o2],
                 key=lambda o: min(d2(o.pos, tp), d3(o.pos, mp)))
        if not done or d3(m2.pos, mp) < 1e-6:
            tries[k] += 1
        pos[pk], pos[ok] = tuple(m2.pos), tuple(o2.pos)
