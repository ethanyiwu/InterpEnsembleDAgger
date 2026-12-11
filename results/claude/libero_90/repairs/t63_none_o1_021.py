def program(robot):
    def scene():
        objs = robot.objects()
        return [o for o in objs if o.category == "bowl"], next(o for o in objs if o.category == "tray")

    def d(a, p):
        return math.hypot(a.pos[0] - p[0], a.pos[1] - p[1])

    def in_tray(o, t):
        return abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01 and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01

    def stack_of(bowls):
        best = None
        for a in bowls:
            for b in bowls:
                if a is not b and d(a, b.pos) < 0.06 and a.pos[2] > b.pos[2] + 0.002:
                    if best is None or a.pos[2] - b.pos[2] > best[0].pos[2] - best[1].pos[2]:
                        best = (a, b)
        return best

    def done():
        bowls, tray = scene()
        s = stack_of(bowls)
        return bool(s) and all(in_tray(o, tray) for o in s)

    def put_in_tray(o, tray):
        robot.grasp(o)
        try:
            robot.place_on(tray)
        except Exception:
            robot.place_at(tray.pos[0], tray.pos[1])

    def put_on(o, base):
        robot.grasp(o)
        try:
            robot.place_on(base)
        except Exception:
            robot.place_at(base.pos[0], base.pos[1])

    bowls, tray = scene()
    if len(bowls) < 2:
        return
    lp = max(bowls, key=lambda o: o.pos[1]).pos
    rp = min(bowls, key=lambda o: o.pos[1]).pos

    # 1) Right bowl into the tray, then left bowl on top of it.
    for _ in range(8):
        if done():
            return
        bowls, tray = scene()
        inside = [o for o in bowls if in_tray(o, tray)]
        try:
            if not inside:
                put_in_tray(min(bowls, key=lambda o: d(o, rp)), tray)
            else:
                base = min(inside, key=lambda o: (o.pos[2], d(o, tray.pos)))
                others = [o for o in bowls if o is not base]
                if not others:
                    return
                top = min(others, key=lambda o: d(o, base.pos) if in_tray(o, tray) else d(o, lp) + 1)
                put_on(top, base)
        except Exception:
            pass

    # 2) Fallback: stack in place, then move the stack into the tray.
    for _ in range(4):
        if done():
            return
        bowls, tray = scene()
        s = stack_of(bowls)
        try:
            if not s:
                right = min(bowls, key=lambda o: d(o, rp))
                left = min([o for o in bowls if o is not right], key=lambda o: d(o, lp))
                put_on(left, right)
            else:
                put_in_tray(s[1], tray)
        except Exception:
            pass
