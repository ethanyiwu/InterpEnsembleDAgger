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
        return (x, y, p[2])

    a, b = bowls()
    if close(a, b):
        top, bot = sorted((a, b), key=lambda o: -o.pos[2])
        aside(top, bot)

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    R, L = bs[0].pos, bs[-1].pos

    def get():
        a, b = bowls()
        if close(a, b):
            return (a, b) if a.pos[2] <= b.pos[2] else (b, a)
        if d2(a, L) + d2(b, R) <= d2(a, R) + d2(b, L):
            return a, b
        return b, a

    for _ in range(8):
        left, right = get()
        L, R = left.pos, right.pos
        if on(right, left) and in_tray(left) and in_tray(right):
            return
        if not in_tray(left):
            if close(right, left):
                R = aside(right, left)
                continue
            t = tray()
            if act(left, robot.place_on, t) or act(left, robot.place_at, t.pos[0], t.pos[1]):
                L = t.pos
            continue
        if not (act(right, robot.place_on, left)
                or act(right, robot.place_at, left.pos[0], left.pos[1])):
            continue
