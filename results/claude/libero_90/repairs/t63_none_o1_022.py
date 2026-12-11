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

    def stacked():
        return bool(stack_of(scene()[0]))

    def act(pick, dest, check):
        # Try place_on first, then place_at; verify the result after every attempt.
        for mode in (0, 1, 0, 1):
            if check():
                return True
            bowls, tray = scene()
            o = pick(bowls, tray)
            if o is None:
                return False
            t = dest(bowls, tray, o)
            try:
                robot.grasp(o)
                if mode == 0:
                    robot.place_on(t)
                else:
                    robot.place_at(t.pos[0], t.pos[1])
            except Exception:
                continue
        return check()

    bowls, tray = scene()
    if len(bowls) < 2:
        return
    lp = max(bowls, key=lambda o: o.pos[1]).pos
    rp = min(bowls, key=lambda o: o.pos[1]).pos

    def near(bs, p, excl=None):
        c = [o for o in bs if o is not excl]
        return min(c, key=lambda o: d(o, p)) if c else None

    # 1) Stack left bowl on right bowl in place, then move the stack into the tray.
    if not done() and not stacked():
        act(lambda b, t: near(b, lp),
            lambda b, t, o: near(b, rp, o),
            stacked)
    if not done() and stacked():
        act(lambda b, t: (stack_of(b) or (None, None))[1],
            lambda b, t, o: t,
            done)

    # 2) Fallback: right bowl into tray, then left bowl on top of it.
    for _ in range(4):
        if done():
            return
        bowls, tray = scene()
        inside = [o for o in bowls if in_tray(o, tray)]
        if not inside:
            act(lambda b, t: near(b, rp),
                lambda b, t, o: t,
                lambda: any(in_tray(o, scene()[1]) for o in scene()[0]))
        else:
            base = min(inside, key=lambda o: (o.pos[2], d(o, tray.pos)))
            bp = base.pos

            def pick_top(b, t):
                others = [o for o in b if d(o, bp) > 0.02 or abs(o.pos[2] - bp[2]) > 0.002]
                return min(others, key=lambda o: d(o, lp)) if others else None

            act(pick_top,
                lambda b, t, o: near(b, bp, o),
                done)
