def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d2(p, q):
        return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2

    def in_tray(o):
        t = tray()
        return all(abs(o.pos[i] - t.pos[i]) < t.size[i] / 2 + 0.01 for i in (0, 1))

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

    trk = {"T": min(bowls(), key=lambda o: o.pos[1]).pos}

    def get():
        a, b = bowls()
        if on(a, b):
            B, T = b, a
        elif on(b, a):
            B, T = a, b
        elif in_tray(a) != in_tray(b):
            B, T = (a, b) if in_tray(a) else (b, a)
        elif in_tray(a) and in_tray(b):
            B, T = (a, b) if a.pos[2] <= b.pos[2] else (b, a)
        else:
            B, T = (b, a) if d2(a.pos, trk["T"]) < d2(b.pos, trk["T"]) else (a, b)
        trk["T"] = T.pos
        return B, T

    offs = [(0, 0), (-0.06, 0), (0.06, 0), (0, -0.03), (0, 0.03)]
    fails = 0
    for i in range(30):
        base, top = get()
        t = tray()
        if on(top, base) and in_tray(base) and in_tray(top):
            return
        if in_tray(base):
            if not act(top, robot.place_on, base):
                act(top, robot.place_at, base.pos[0], base.pos[1])
            continue
        if fails >= 4 and not on(top, base):
            if not act(top, robot.place_on, base):
                fails += 1
            continue
        if fails % 2 == 0:
            ok = act(base, robot.place_on, t)
        else:
            o = offs[(fails // 2) % len(offs)]
            ok = act(base, robot.place_at, t.pos[0] + o[0], t.pos[1] + o[1])
        if not ok or not in_tray(get()[0]):
            fails += 1
