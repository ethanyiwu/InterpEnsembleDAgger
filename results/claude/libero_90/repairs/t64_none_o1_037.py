def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o):
        t = tray()
        return all(abs(o.pos[i] - t.pos[i]) < t.size[i] / 2 for i in (0, 1))

    def d2(o, p):
        return sum((o.pos[i] - p[i]) ** 2 for i in range(3))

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
        return act(obj, robot.place_at, p[0], p[1] + (-0.15 if ty > p[1] else 0.15))

    def to_tray(obj, k):
        t = tray()
        k %= 3
        if k == 0:
            return act(obj, robot.place_on, t)
        dx = (0, -t.size[0] / 4, t.size[0] / 4)[k]
        return act(obj, robot.place_at, t.pos[0] + dx, t.pos[1])

    def moved(p):
        return not any(d2(o, p) < 1e-4 for o in bowls())

    a, b = bowls()
    if close(a, b):
        top, bot = sorted((a, b), key=lambda o: -o.pos[2])
        aside(top, bot)

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    R, L = bs[0].pos, bs[-1].pos

    def get():
        nonlocal L, R
        a, b = bowls()
        if close(a, b):
            left, right = (a, b) if a.pos[2] <= b.pos[2] else (b, a)
        elif d2(a, L) + d2(b, R) <= d2(a, R) + d2(b, L):
            left, right = a, b
        else:
            left, right = b, a
        L, R = left.pos, right.pos
        return left, right

    k = s = stuck = 0
    for _ in range(20):
        left, right = get()
        if on(right, left) and in_tray(left) and in_tray(right):
            return
        if not in_tray(left):
            if close(right, left):
                aside(right, left)
                continue
            p = left.pos
            to_tray(left, k)
            k += 1
        else:
            p = right.pos
            if s % 2 == 0:
                act(right, robot.place_on, left)
            else:
                act(right, robot.place_at, left.pos[0], left.pos[1])
            s += 1
        if moved(p):
            stuck = 0
        else:
            stuck += 1
            if stuck >= 2:
                L, R = R, L
                stuck = 0
