def program(robot):
    def scene():
        objs = robot.objects()
        return [o for o in objs if o.category == "bowl"], next(o for o in objs if o.category == "tray")

    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    def in_tray(o, t):
        return abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2

    bowls, tray = scene()
    left0 = max(bowls, key=lambda o: o.pos[1])
    right0 = min(bowls, key=lambda o: o.pos[1])

    fallback = False
    prev = None
    for _ in range(10):
        bowls, tray = scene()
        if len(bowls) < 2:
            break
        l = min(bowls, key=lambda o: d(o, left0))
        r = min([o for o in bowls if o is not l], key=lambda o: d(o, right0))
        pair = [l, r]
        key = tuple(round(c, 2) for o in pair for c in o.pos)
        if key == prev:
            fallback = True
        prev = key
        stacked = d(l, r) < 0.07
        ins = [o for o in pair if in_tray(o, tray)]
        outs = [o for o in pair if not in_tray(o, tray)]
        if stacked and not outs:
            break
        try:
            if stacked:
                robot.grasp(min(pair, key=lambda o: (o.pos[2], d(o, right0))))
                robot.place_on(tray)
            elif ins and outs:
                robot.grasp(outs[0])
                robot.place_on(ins[0])
            elif fallback and not ins:
                robot.grasp(r)
                robot.place_on(tray)
            else:
                robot.grasp(l)
                robot.place_on(r)
        except Exception:
            pass
