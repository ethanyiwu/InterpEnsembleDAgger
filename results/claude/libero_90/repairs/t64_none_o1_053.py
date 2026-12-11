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

    rp = min(bowls(), key=lambda o: o.pos[1]).pos

    def split():
        bs = bowls()
        R = min(bs, key=lambda o: d2(o.pos, rp))
        L = next(o for o in bs if o is not R)
        return R, L

    offs = [(0, 0), (-0.05, 0), (0.05, 0), (0, -0.03), (0, 0.03)]
    for i in range(10):
        R, L = split()
        if in_tray(L):
            break
        t = tray()
        if i % 2 == 0:
            ok = act(L, robot.place_on, t)
        else:
            o = offs[(i // 2) % len(offs)]
            ok = act(L, robot.place_at, t.pos[0] + o[0], t.pos[1] + o[1])

    for i in range(10):
        a, b = bowls()
        if in_tray(a) and in_tray(b) and (on(a, b) or on(b, a)):
            return
        ins = [o for o in (a, b) if in_tray(o)]
        if not ins:
            return
        L = min(ins, key=lambda o: o.pos[2])
        R = a if L is b else b
        if not act(R, robot.place_on, L):
            act(R, robot.place_at, L.pos[0], L.pos[1])
