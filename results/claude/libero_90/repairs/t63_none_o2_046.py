def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d(p, q):
        return math.dist(p[:2], q[:2])

    def in_tray(o):
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def stacked(top, bot):
        return d(top.pos, bot.pos) < 0.06 and top.pos[2] > bot.pos[2]

    b0 = sorted(bowls(), key=lambda o: o.pos[1])
    P = [b0[-1].pos, b0[0].pos]  # [left, right]

    def get():
        a, b = bowls()[:2]
        if (math.dist(a.pos, P[0]) + math.dist(b.pos, P[1])
                > math.dist(a.pos, P[1]) + math.dist(b.pos, P[0])):
            a, b = b, a
        return a, b

    def update(k):
        a, b = bowls()[:2]
        if math.dist(a.pos, P[1 - k]) > math.dist(b.pos, P[1 - k]):
            a, b = b, a
        P[1 - k], P[k] = a.pos, b.pos

    def tray_spots(o):
        t = tray()
        hx = max(t.size[0] / 2 - o.size[0] / 2 - 0.01, 0)
        return [(t.pos[0], t.pos[1]), (t.pos[0] + hx, t.pos[1]), (t.pos[0] - hx, t.pos[1])]

    def act(k, targets, ok):
        for tg in targets:
            o = get()[k]
            old = o.pos
            try:
                robot.grasp(o)
            except PrimitiveError:
                continue
            try:
                if isinstance(tg, tuple):
                    robot.place_at(tg[0], tg[1])
                else:
                    robot.place_on(tg)
            except PrimitiveError:
                for dx, dy in ((0, 0), (0.08, 0), (-0.08, 0), (0, 0.08), (0, -0.08)):
                    try:
                        robot.place_at(old[0] + dx, old[1] + dy)
                        break
                    except PrimitiveError:
                        pass
            update(k)
            if ok():
                return

    for _ in range(6):
        L, R = get()
        if stacked(L, R) and in_tray(L) and in_tray(R):
            return
        if stacked(R, L) or not in_tray(R):
            act(1, [tray()] + tray_spots(R), lambda: in_tray(get()[1]))
        else:
            act(0, [R, (R.pos[0], R.pos[1])], lambda: stacked(*get()))
