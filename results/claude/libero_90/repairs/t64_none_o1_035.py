def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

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
        return close(a, b) and a.pos[2] > b.pos[2] + 0.005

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
            return act(obj, robot.place_on, t)
        dx = (0, 0, -t.size[0] / 4, t.size[0] / 4)[k]
        return act(obj, robot.place_at, t.pos[0] + dx, t.pos[1])

    a, b = sorted(bowls(), key=lambda o: o.pos[1])
    if close(a, b):
        top, bot = sorted((a, b), key=lambda o: -o.pos[2])
        ty, p = tray().pos[1], bot.pos
        act(top, robot.place_at, p[0], p[1] + (-0.15 if ty > p[1] else 0.15))

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    R, L = bs[0].pos, bs[-1].pos
    L0 = L

    def get():
        nonlocal L, R
        a, b = bowls()
        if dist(a, L) + dist(b, R) <= dist(a, R) + dist(b, L):
            left, right = a, b
        else:
            left, right = b, a
        L, R = left.pos, right.pos
        return left, right

    k = s = fails = 0
    for _ in range(30):
        left, right = get()
        st = on(right, left)
        if st and in_tray(left) and in_tray(right):
            return
        if st or (not in_tray(left) and fails < 3):
            if not to_tray(left, k) or not in_tray(get()[0]):
                fails += 1
            k += 1
        else:
            if s % 2 == 0:
                act(right, robot.place_on, left)
            else:
                act(right, robot.place_at, left.pos[0], left.pos[1])
            s += 1
            left, right = get()
            if s % 4 == 0 and not on(right, left) and in_tray(left):
                act(left, robot.place_at, L0[0], L0[1])
                fails = 99
