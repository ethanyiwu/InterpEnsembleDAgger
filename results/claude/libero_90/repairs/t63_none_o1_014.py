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

    for _ in range(8):
        bowls, tray = scene()
        if len(bowls) < 2:
            break
        l = min(bowls, key=lambda o: d(o, left0))
        r = min([o for o in bowls if o is not l], key=lambda o: d(o, right0))
        stacked = d(l, r) < 0.07
        if stacked and in_tray(l, tray) and in_tray(r, tray):
            break
        try:
            if stacked:
                top = max([l, r], key=lambda o: o.pos[2])
                robot.grasp(top)
                robot.place_at(top.pos[0], top.pos[1] + 0.15)
            elif not in_tray(r, tray):
                robot.grasp(r)
                robot.place_on(tray)
            else:
                robot.grasp(l)
                robot.place_on(r)
        except Exception:
            pass
