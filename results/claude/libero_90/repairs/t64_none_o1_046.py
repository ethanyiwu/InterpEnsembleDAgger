def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d2(p, q):
        return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2

    z0 = min(o.pos[2] for o in bowls())

    def in_tray(o):
        t = tray()
        d = [abs(o.pos[i] - t.pos[i]) for i in (0, 1)]
        if all(d[i] < t.size[i] / 2 for i in (0, 1)):
            return True
        return all(d[i] < t.size[i] for i in (0, 1)) and o.pos[2] > z0 + 0.003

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

    def get():
        a, b = bowls()
        if close(a, b) or close(b, a):
            B, T = (a, b) if a.pos[2] <= b.pos[2] else (b, a)
        elif d2(a.pos, trk["B"]) + d2(b.pos, trk["T"]) <= d2(a.pos, trk["T"]) + d2(b.pos, trk["B"]):
            B, T = a, b
        else:
            B, T = b, a
        trk["B"], trk["T"] = B.pos, T.pos
        return B, T

    offs = [None, (0, 0), (-0.06, 0), (0.06, 0), (0, -0.03), (0, 0.03)]

    def to_tray(obj, i):
        t = tray()
        o = offs[i % len(offs)]
        if o is None:
            act(obj, robot.place_on, t)
        else:
            act(obj, robot.place_at, t.pos[0] + o[0], t.pos[1] + o[1])

    def stack(top, base, i):
        if i % 2 == 0:
            if not act(top, robot.place_on, base):
                act(top, robot.place_at, base.pos[0], base.pos[1])
        else:
            act(top, robot.place_at, base.pos[0], base.pos[1])

    base_tries = 0
    move_tries = 0
    stack_tries = 0
    for _ in range(40):
        base, top = get()
        stacked = on(top, base)
        if stacked and in_tray(base):
            return
        if stacked:
            to_tray(base, move_tries)
            move_tries += 1
            if move_tries > 12:
                return
        elif in_tray(base) or base_tries >= 2:
            stack(top, base, stack_tries)
            stack_tries += 1
            if stack_tries > 12:
                return
        else:
            to_tray(base, base_tries)
            base_tries += 1
