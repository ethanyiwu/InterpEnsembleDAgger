def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d2(p, q):
        return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2

    def D(o, p):
        return sum((o.pos[i] - p[i]) ** 2 for i in range(3))

    def in_tray(o):
        t = tray()
        h = max(t.size[0], t.size[1]) / 2
        return all(abs(o.pos[i] - t.pos[i]) < max(t.size[i] / 2, min(h, t.size[i] / 2 + 0.03)) for i in (0, 1))

    def stacked(a, b):
        r = 0.6 * max(a.size[0], a.size[1], b.size[0], b.size[1])
        return d2(a.pos, b.pos) < r * r

    bs = bowls()
    st = {"R": min(bs, key=lambda o: o.pos[1]).pos,
          "L": max(bs, key=lambda o: o.pos[1]).pos}

    def get():
        a, b = bowls()
        if D(a, st["R"]) + D(b, st["L"]) > D(b, st["R"]) + D(a, st["L"]):
            a, b = b, a
        st["R"], st["L"] = a.pos, b.pos
        return {"R": a, "L": b}

    def act(name, fn, *args):
        obj = get()[name]
        ok = True
        try:
            robot.grasp(obj)
            fn(*args)
        except PrimitiveError:
            ok = False
        get()
        return ok

    def done():
        g = get()
        T, B = g["R"], g["L"]
        return in_tray(B) and in_tray(T) and stacked(T, B) and T.pos[2] >= B.pos[2] - 0.005

    def to_tray(name):
        offs = [(0, 0), (0.04, 0), (-0.04, 0), (0, 0.03), (0, -0.03)]
        for i in range(6):
            if in_tray(get()[name]):
                return True
            t = tray()
            if i % 2 == 0:
                act(name, robot.place_on, t)
            else:
                dx, dy = offs[(i // 2) % len(offs)]
                act(name, robot.place_at, t.pos[0] + dx, t.pos[1] + dy)
        return in_tray(get()[name])

    def stack(top, base):
        for _ in range(4):
            g = get()
            T, B = g[top], g[base]
            if stacked(T, B) and T.pos[2] >= B.pos[2] - 0.005:
                return True
            if not act(top, robot.place_on, B):
                B = get()[base]
                act(top, robot.place_at, B.pos[0], B.pos[1])
        g = get()
        return stacked(g[top], g[base])

    for _ in range(3):
        if done():
            return
        if not in_tray(get()["L"]):
            to_tray("L")
        stack("R", "L")
        if done():
            return
        g = get()
        if not in_tray(g["R"]) and in_tray(g["L"]):
            to_tray("R")
