def program(robot):
    def d2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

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

    fails = 0
    for _ in range(16):
        if done():
            return
        bs = sorted(bowls(), key=lambda o: o.pos[1])
        inn = [o for o in bs if in_tray(o)]
        t = tray()
        if stacked():
            bot = min(bs, key=lambda o: o.pos[2])
            act(bot, robot.place_on, t)
        elif len(inn) == 1:
            act(next(o for o in bs if o is not inn[0]), robot.place_on, inn[0])
        elif inn or fails >= 4:
            act(bs[0], robot.place_on, bs[-1])
        else:
            k = fails % 4
            if k == 0:
                ok = act(bs[-1], robot.place_on, t)
            else:
                dx = (0, 0, -t.size[0] / 4, t.size[0] / 4)[k]
                ok = act(bs[-1], robot.place_at, t.pos[0] + dx, t.pos[1])
            if not ok or not any(in_tray(o) for o in bowls()):
                fails += 1
