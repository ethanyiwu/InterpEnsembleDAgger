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

    def near(p):
        return min(bowls(), key=lambda o: d2(o.pos, p))

    def done():
        a, b = bowls()
        return in_tray(a) and in_tray(b) and (on(a, b) or on(b, a))

    offs = [(0, 0), (-0.05, 0), (0.05, 0), (0, -0.03), (0, 0.03)]

    def to_tray(p, tries=6):
        # move bowl currently near p into the tray; return its new pos or None
        for i in range(tries):
            b = near(p)
            if in_tray(b):
                return b.pos
            t = tray()
            if i % 2 == 0:
                act(b, robot.place_on, t)
            else:
                o = offs[(i // 2) % len(offs)]
                act(b, robot.place_at, t.pos[0] + o[0], t.pos[1] + o[1])
            nb = near(p) if d2(near(p).pos, p) < 1e-6 else None
            if nb is None:
                # it moved; find the bowl now in the tray
                ins = [o for o in bowls() if in_tray(o)]
                if ins:
                    return min(ins, key=lambda o: o.pos[2]).pos
                p = None
                return None
        return None

    def stack(top_p, base_p, tries=6):
        for _ in range(tries):
            T, B = near(top_p), near(base_p)
            if T is B:
                return True
            if on(T, B):
                return True
            if not act(T, robot.place_on, B):
                act(T, robot.place_at, B.pos[0], B.pos[1])
            top_p = near(top_p).pos
        T, B = near(top_p), near(base_p)
        return on(T, B)

    bs = bowls()
    rp = min(bs, key=lambda o: o.pos[1]).pos
    lp = max(bs, key=lambda o: o.pos[1]).pos

    # Plan A: left bowl into tray, then right bowl on it
    np_ = to_tray(lp)
    if np_ is not None:
        stack(rp, np_)
        if done():
            return

    # Plan B: stack right on left in place, then move the stack into the tray
    bs = bowls()
    R, L = near(rp), near(lp)
    if R is not L and not on(R, L):
        stack(R.pos, L.pos)
    for i in range(6):
        if done():
            return
        a, b = bowls()
        base = a if b.pos[2] > a.pos[2] else b
        t = tray()
        if i % 2 == 0:
            act(base, robot.place_on, t)
        else:
            o = offs[(i // 2) % len(offs)]
            act(base, robot.place_at, t.pos[0] + o[0], t.pos[1] + o[1])

    # Plan C: whichever bowl can reach the tray becomes the base, stack the other on it
    for i in range(10):
        if done():
            return
        a, b = bowls()
        ins = [o for o in (a, b) if in_tray(o)]
        if not ins:
            for o in sorted((a, b), key=lambda o: -d2(o.pos, lp)):
                if act(o, robot.place_on, tray()):
                    break
            continue
        base = min(ins, key=lambda o: o.pos[2])
        top = a if base is b else b
        if not act(top, robot.place_on, base):
            act(top, robot.place_at, base.pos[0], base.pos[1])
