def program(robot):
    def d2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def bowls():
        return sorted((o for o in robot.objects() if o.category == "bowl"), key=lambda o: o.pos[1])

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o):
        t = tray()
        return all(abs(o.pos[i] - t.pos[i]) < t.size[i] / 2 for i in (0, 1))

    def stacked():
        a, b = bowls()
        r = max(a.size[0], a.size[1]) / 2
        return d2(a.pos, b.pos) < r * r

    def done():
        return stacked() and all(in_tray(o) for o in bowls())

    def act(obj, fn, *args):
        try:
            robot.grasp(obj)
            fn(*args)
            return True
        except PrimitiveError:
            return False

    if done():
        return
    if stacked():
        top, bot = sorted(bowls(), key=lambda o: -o.pos[2])
        ty, p = tray().pos[1], bot.pos
        act(top, robot.place_at, p[0], p[1] + (-0.15 if ty > p[1] else 0.15))

    tfail = sfail = pfail = mfail = 0
    for _ in range(16):
        if done():
            return
        bs = bowls()
        t = tray()
        inn = [o for o in bs if in_tray(o)]
        if stacked():
            bot = min(bs, key=lambda o: o.pos[2])
            if mfail % 2 == 0:
                act(bot, robot.place_on, t)
            else:
                act(bot, robot.place_at, t.pos[0], t.pos[1])
            mfail += 1
        elif len(inn) == 2:
            act(bs[0], robot.place_on, bs[-1])
        elif len(inn) == 1:
            base = inn[0]
            other = next(o for o in bs if o is not base)
            if sfail % 2 == 0:
                act(other, robot.place_on, base)
            else:
                act(other, robot.place_at, base.pos[0], base.pos[1])
            sfail += 1
        elif pfail < 4:
            right, left = bs[0], bs[-1]
            if pfail % 2 == 0:
                act(right, robot.place_on, left)
            else:
                act(right, robot.place_at, left.pos[0], left.pos[1])
            pfail += 1
        else:
            left = bs[-1]
            k = tfail % 4
            if k == 0:
                act(left, robot.place_on, t)
            else:
                dx = (0, 0, -t.size[0] / 4, t.size[0] / 4)[k]
                act(left, robot.place_at, t.pos[0] + dx, t.pos[1])
            if not any(in_tray(o) for o in bowls()):
                tfail += 1
