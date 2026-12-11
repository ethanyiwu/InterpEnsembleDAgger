def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d2(p, q):
        return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2

    z0 = min(o.pos[2] for o in bowls())
    flag = {"B": None}

    def tdist(o):
        t = tray()
        return [abs(o.pos[i] - t.pos[i]) for i in (0, 1)], t

    def in_tray(o):
        d, t = tdist(o)
        if all(d[i] < t.size[i] / 2 for i in (0, 1)):
            return True
        if all(d[i] < t.size[i] for i in (0, 1)) and o.pos[2] > z0 + 0.003:
            return True
        f = flag["B"]
        return f is not None and d2(o.pos, f) < 0.0004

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
    hops = 0
    swapped = False
    stack_tries = 0
    for _ in range(60):
        base, top = get()
        if on(top, base) and in_tray(base):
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
                hops = 0
                continue
            t = tray()
            o = offs[k]
            pre = base.pos
            if o is None:
                ok = act(base, robot.place_on, t)
            else:
                ok = act(base, robot.place_at, t.pos[0] + o[0], t.pos[1] + o[1])
            st["last"] = "B"
            b2, t2 = get()
            if ok and o is None and d2(b2.pos, pre) > 0.0025:
                d, t = tdist(b2)
                if all(d[i] < t.size[i] for i in (0, 1)):
                    flag["B"] = b2.pos
            if not in_tray(b2):
                if ok and d2(b2.pos, pre) < 0.0001 and hops < 3:
                    hops += 1
                    tp = tray().pos
                    mx, my = (pre[0] + tp[0]) / 2, (pre[1] + tp[1]) / 2
                    if d2((mx, my), t2.pos) < 0.012:
                        mx += 0.12 if mx >= t2.pos[0] else -0.12
                    act(b2, robot.place_at, mx, my)
                    st["last"] = "B"
                else:
                    k += 1
            continue
        stack_tries += 1
        if stack_tries > 6:
            return
        if stack_tries % 2 == 1:
            ok = act(top, robot.place_on, base)
        else:
            ok = act(top, robot.place_at, base.pos[0], base.pos[1])
        if not ok:
            act(top, robot.place_at, base.pos[0], base.pos[1])
        st["last"] = "T"
