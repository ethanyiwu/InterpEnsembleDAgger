def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d2(a, p):
        return (a.pos[0] - p[0]) ** 2 + (a.pos[1] - p[1]) ** 2

    def in_tray(o):
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def stacked_in_tray():
        bs = sorted(bowls(), key=lambda o: o.pos[2])
        bot, top = bs[0], bs[-1]
        return (in_tray(bot) and d2(top, bot.pos) < 0.04 ** 2
                and top.pos[2] > bot.pos[2] + 0.01)

    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    right_pos = bs[0].pos

    # Carrying a stacked pair is unreliable, so build the stack inside the tray.
    for _ in range(3):
        bs = bowls()
        right = min(bs, key=lambda o: d2(o, right_pos))
        left = next(o for o in bs if o is not right)
        if not in_tray(left):
            pick(left)
            robot.place_on(tray())
            continue
        pick(right)
        robot.place_on(left)
        if stacked_in_tray():
            return
        # Re-locate the right bowl (wherever it ended up) for a retry.
        bs = bowls()
        left = min(bs, key=lambda o: d2(o, tray().pos) - (1 if in_tray(o) else 0))
        right_pos = next(o for o in bs if o is not left).pos
