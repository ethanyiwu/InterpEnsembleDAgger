def program(robot):
    def bowls():
        return sorted((o for o in robot.objects() if o.category == "bowl"), key=lambda o: o.pos[1])

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o):
        t = tray()
        return all(abs(o.pos[i] - t.pos[i]) < t.size[i] / 2 for i in (0, 1))

    def dist(o, p):
        return math.sqrt(sum((o.pos[i] - p[i]) ** 2 for i in range(3)))

    def close(a, b):
        r = max(b.size[0], b.size[1]) / 2
        return (a.pos[0] - b.pos[0]) ** 2 + (a.pos[1] - b.pos[1]) ** 2 < r * r

    def on(a, b):
        return close(a, b) and a.pos[2] > b.pos[2]

    def act(obj, fn, *args):
        try:
            robot.grasp(obj)
            fn(*args)
            return True
        except PrimitiveError:
            return False

    def to_tray(obj, k):
        t = tray()
        k %= 4
        if k == 0:
            act(obj, robot.place_on, t)
        else:
            dx = (0, 0, -t.size[0] / 4, t.size[0] / 4)[k]
            act(obj, robot.place_at, t.pos[0] + dx, t.pos[1])

    def unmoved(p):
        return any(dist(o, p) < 0.005 for o in bowls())

    a, b = bowls()
    if close(a, b):
        top, bot = sorted((a, b), key=lambda o: -o.pos[2])
        ty, p = tray().pos[1], bot.pos
        act(top, robot.place_at, p[0], p[1] + (-0.15 if ty > p[1] else 0.15))

    bs = bowls()
    R, L = bs[0].pos, bs[-1].pos
    k = s = fails = 0
    for _ in range(30):
        a, b = bowls()
        if dist(a, L) + dist(b, R) <= dist(a, R) + dist(b, L):
            left, right = a, b
        else:
            left, right = b, a
        L, R = left.pos, right.pos
        if on(right, left) and in_tray(left) and in_tray(right):
            return
        stuck = fails >= 4
        if on(right, left) or (not in_tray(left) and not stuck):
            p = left.pos
            to_tray(left, k)
            k += 1
            if unmoved(p) and not on(right, left):
                fails += 1
        else:
            if s % 2 == 0:
                act(right, robot.place_on, left)
            else:
                act(right, robot.place_at, left.pos[0], left.pos[1])
            s += 1
