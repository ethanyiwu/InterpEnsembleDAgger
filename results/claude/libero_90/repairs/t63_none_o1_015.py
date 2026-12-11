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
            robot.place_on(tray)
        else:
            robot.place_at(tray.pos[0], tray.pos[1])

    bowls, tray = scene()
    left0 = max(bowls, key=lambda o: o.pos[1])
    right0 = min(bowls, key=lambda o: o.pos[1])

    move_tries = 0
    stack_moves = 0
    for _ in range(10):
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
                bot = min([l, r], key=lambda o: o.pos[2])
                k = stack_moves
                stack_moves += 1
                put_in_tray(bot, tray, k)
            elif not in_tray(r, tray) and move_tries < 2:
                k = move_tries
                move_tries += 1
                put_in_tray(r, tray, k)
            else:
                robot.grasp(l)
                robot.place_on(r)
        except Exception:
            pass
