def program(robot):
    def scene():
        objs = robot.objects()
        return [o for o in objs if o.category == "bowl"], next(o for o in objs if o.category == "tray")

    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    def in_tray(o, t):
        return abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2

    def put_in_tray(o, tray, k):
        robot.grasp(o)
        if k % 2 == 0:
            robot.place_at(tray.pos[0], tray.pos[1])
        else:
            robot.place_on(tray)

    bowls, tray = scene()
    left0 = max(bowls, key=lambda o: o.pos[1])
    right0 = min(bowls, key=lambda o: o.pos[1])

    stack_tries = 0
    tray_moves = 0
    for _ in range(12):
        bowls, tray = scene()
        if len(bowls) < 2:
            break
        l = min(bowls, key=lambda o: d(o, left0))
        r = min([o for o in bowls if o is not l], key=lambda o: d(o, right0))
        stacked = d(l, r) < 0.07
        lt, rt = in_tray(l, tray), in_tray(r, tray)
        if stacked and lt and rt:
            break
        try:
            if stacked:
                bot = min([l, r], key=lambda o: o.pos[2])
                k = tray_moves
                tray_moves += 1
                put_in_tray(bot, tray, k)
            elif lt != rt:
                top, base = (r, l) if lt else (l, r)
                robot.grasp(top)
                robot.place_on(base)
            elif lt and rt:
                robot.grasp(l)
                robot.place_on(r)
            elif stack_tries < 3:
                stack_tries += 1
                robot.grasp(l)
                robot.place_on(r)
            else:
                k = tray_moves
                tray_moves += 1
                put_in_tray(r, tray, k)
        except Exception:
            pass
