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

    def close(a, b):
        r = max(b.size[0], b.size[1]) / 2
        return d2(a.pos, b.pos) < r * r

    def on(a, b):
        return close(a, b) and a.pos[2] > b.pos[2] + 0.003

    def act(obj, fn, *args):
        try:
            robot.grasp(obj)
            fn(*args)
            return True
        except PrimitiveError:
            return False

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    trk = {"B": bs[-1].pos, "T": bs[0].pos}

    def get():
        a, b = bowls()
        if (close(a, b) or close(b, a)) and abs(a.pos[2] - b.pos[2]) > 0.003:
            B, T = (a, b) if a.pos[2] < b.pos[2] else (b, a)
        elif d2(a.pos, trk["B"]) + d2(b.pos, trk["T"]) <= d2(a.pos, trk["T"]) + d2(b.pos, trk["B"]):
            B, T = a, b
        else:
            B, T = b, a
        trk["B"], trk["T"] = B.pos, T.pos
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
        if on(top, base) or fails >= 3:
            if not on(top, base):
                if not act(top, robot.place_on, base):
                    act(top, robot.place_at, base.pos[0], base.pos[1])
                continue
            if not act(base, robot.place_on, t):
                o = offs[i % len(offs)]
                act(base, robot.place_at, t.pos[0] + o[0], t.pos[1] + o[1])
            continue
        if act(base, robot.place_on, t):
            continue
        o = offs[i % len(offs)]
        if not act(base, robot.place_at, t.pos[0] + o[0], t.pos[1] + o[1]):
            fails += 1
        elif not in_tray(get()[0]):
            fails += 1
