def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o):
        t = tray()
        return all(abs(o.pos[i] - t.pos[i]) < t.size[i] / 2 for i in (0, 1))

    def d2(o, p):
        return sum((o.pos[i] - p[i]) ** 2 for i in range(2))

    def close(a, b):
        r = max(b.size[0], b.size[1]) / 2
        return (a.pos[0] - b.pos[0]) ** 2 + (a.pos[1] - b.pos[1]) ** 2 < r * r

    def on(a, b):
        return close(a, b) and a.pos[2] > b.pos[2] + 0.005

    def act(obj, fn, *args):
        try:
            robot.grasp(obj)
            fn(*args)
            return True
        except PrimitiveError:
            return False

    def aside(obj, ref):
        ty, p = tray().pos[1], ref.pos
        x, y = p[0], p[1] + (-0.15 if ty > p[1] else 0.15)
        act(obj, robot.place_at, x, y)

    a, b = bowls()
    if close(a, b):
        top, bot = sorted((a, b), key=lambda o: -o.pos[2])
        aside(top, bot)

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    trk = [bs[-1].pos, bs[0].pos]
    st = {"swap": False}

    def get():
        a, b = bowls()
        if close(a, b):
            return (a, b) if a.pos[2] <= b.pos[2] else (b, a)
        L, R = trk
        if d2(a, L) + d2(b, R) <= d2(a, R) + d2(b, L):
            l, r = a, b
        else:
            l, r = b, a
        trk[0], trk[1] = l.pos, r.pos
        return (r, l) if st["swap"] else (l, r)

    offs = [None, (0, 0), (-0.05, 0), (0.05, 0), (0, -0.02), (0, 0.02),
            (-0.08, 0), (0.08, 0)]
    k = 0
    stack_tries = 0
    for _ in range(16):
        left, right = get()
        if on(right, left) and in_tray(left) and in_tray(right):
            return
        if not in_tray(left):
            if close(right, left):
                aside(right, left)
                continue
            if k >= 3 and not st["swap"]:
                st["swap"] = True
                k = 0
                continue
            if k >= len(offs):
                return
            t = tray()
            before = left.pos
            o = offs[k]
            if o is None:
                ok = act(left, robot.place_on, t)
            else:
                ok = act(left, robot.place_at, t.pos[0] + o[0], t.pos[1] + o[1])
            left2, _ = get()
            moved = d2(left2, before) > 0.0004
            if not ok or not moved or not in_tray(left2):
                k += 1
            continue
        stack_tries += 1
        if stack_tries > 4:
            return
        if not act(right, robot.place_on, left):
            act(right, robot.place_at, left.pos[0], left.pos[1])
