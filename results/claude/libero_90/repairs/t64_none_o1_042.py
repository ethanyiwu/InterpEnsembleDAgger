def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o):
        t = tray()
        return all(abs(o.pos[i] - t.pos[i]) < t.size[i] / 2 for i in (0, 1))

    def d2(p, q):
        return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2

    def close(a, b):
        r = max(b.size[0], b.size[1]) / 2
        return d2(a.pos, b.pos) < r * r

    def on(a, b):
        return close(a, b) and a.pos[2] > b.pos[2] + 0.005

    def act(obj, fn, *args):
        try:
            robot.grasp(obj)
            fn(*args)
            return True
        except PrimitiveError:
            return False

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    trk = {"B": bs[-1].pos, "T": bs[0].pos}
    st = {"last": None}

    def nearest(a, b, p):
        return (a, b) if d2(a.pos, p) <= d2(b.pos, p) else (b, a)

    def get():
        a, b = bowls()
        m, st["last"] = st["last"], None
        if close(a, b) or close(b, a):
            B, T = (a, b) if a.pos[2] <= b.pos[2] else (b, a)
        elif m == "T":
            B, T = nearest(a, b, trk["B"])
        elif m == "B":
            T, B = nearest(a, b, trk["T"])
        elif d2(a.pos, trk["B"]) + d2(b.pos, trk["T"]) <= d2(a.pos, trk["T"]) + d2(b.pos, trk["B"]):
            B, T = a, b
        else:
            B, T = b, a
        trk["B"], trk["T"] = B.pos, T.pos
        return B, T

    offs = [None, (0, 0), (-0.06, 0), (0.06, 0), (0, -0.03), (0, 0.03),
            (-0.1, 0), (0.1, 0), (-0.03, -0.03), (0.03, 0.03)]
    k = 0
    swapped = False
    stack_tries = 0
    for _ in range(40):
        base, top = get()
        if on(top, base) and in_tray(base) and in_tray(top):
            return
        if not in_tray(base):
            if close(top, base) or close(base, top):
                ty, p = tray().pos[1], base.pos
                y = p[1] + (-0.15 if ty > p[1] else 0.15)
                act(top, robot.place_at, p[0], y)
                st["last"] = "T"
                continue
            if k >= len(offs):
                if swapped:
                    return
                swapped = True
                trk["B"], trk["T"] = trk["T"], trk["B"]
                k = 0
                continue
            t = tray()
            o = offs[k]
            if o is None:
                act(base, robot.place_on, t)
            else:
                act(base, robot.place_at, t.pos[0] + o[0], t.pos[1] + o[1])
            st["last"] = "B"
            b2, _ = get()
            if not in_tray(b2):
                k += 1
            continue
        stack_tries += 1
        if stack_tries > 6:
            return
        if not act(top, robot.place_on, base):
            act(top, robot.place_at, base.pos[0], base.pos[1])
        st["last"] = "T"
