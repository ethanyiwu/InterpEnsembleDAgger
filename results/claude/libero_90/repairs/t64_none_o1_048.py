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

    moved = [None]

    def act(key, obj, fn, *args):
        moved[0] = key
        try:
            robot.grasp(obj)
            fn(*args)
            return True
        except PrimitiveError:
            return False

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    home = bs[-1].pos
    trk = {"B": bs[-1].pos, "T": bs[0].pos}

    def get():
        a, b = bowls()
        if close(a, b) or close(b, a):
            B, T = (a, b) if a.pos[2] <= b.pos[2] else (b, a)
        elif moved[0] in ("B", "T"):
            k = "T" if moved[0] == "B" else "B"
            s, m = (a, b) if d2(a.pos, trk[k]) <= d2(b.pos, trk[k]) else (b, a)
            B, T = (s, m) if k == "B" else (m, s)
        elif d2(a.pos, trk["B"]) + d2(b.pos, trk["T"]) <= d2(a.pos, trk["T"]) + d2(b.pos, trk["B"]):
            B, T = a, b
        else:
            B, T = b, a
        trk["B"], trk["T"] = B.pos, T.pos
        return B, T

    offs = [(0, 0), None, (-0.06, 0), (0.06, 0), (0, -0.03), (0, 0.03)]

    def to_tray(obj, i, key=None):
        t = tray()
        o = offs[i % len(offs)]
        if o is None:
            act(key, obj, robot.place_on, t)
        else:
            act(key, obj, robot.place_at, t.pos[0] + o[0], t.pos[1] + o[1])

    def stack(top, base, i):
        if i % 2 == 0:
            if not act("T", top, robot.place_on, base):
                act("T", top, robot.place_at, base.pos[0], base.pos[1])
        else:
            act("T", top, robot.place_at, base.pos[0], base.pos[1])

    move_tries = 0
    stack_tries = 0
    tray_fails = 0
    base_moves = 0
    plan_b = False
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
        else:
            if not plan_b and stack_tries >= 3:
                plan_b = True
            if plan_b and not in_tray(base):
                to_tray(base, base_moves, "B")
                base_moves += 1
                if base_moves > 8:
                    return
                continue
            if in_tray(base) and not plan_b:
                tray_fails += 1
                if tray_fails % 4 == 0:
                    act("B", base, robot.place_at, home[0], home[1])
                    continue
            stack(top, base, stack_tries)
            stack_tries += 1
            if stack_tries > 16:
                return
