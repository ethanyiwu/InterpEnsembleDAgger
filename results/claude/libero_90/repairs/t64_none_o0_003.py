def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def get_tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def d2(a, p):
        return (a.pos[0] - p[0]) ** 2 + (a.pos[1] - p[1]) ** 2

    def near(objs, p):
        return min(objs, key=lambda o: d2(o, p))

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def stacked(t):
        bs = bowls()
        top = max(bs, key=lambda o: o.pos[2])
        bot = min(bs, key=lambda o: o.pos[2])
        return (top.pos[2] - bot.pos[2] > 0.01 and d2(top, bot.pos) < 0.003
                and in_tray(bot, t))

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    right_p, left_p = bs[0].pos, bs[-1].pos

    # Put the left bowl in the tray (check first, then act).
    for _ in range(3):
        tray = get_tray()
        left = near(bowls(), left_p)
        if in_tray(left, tray):
            left_p = left.pos
            break
        pick(left)
        robot.place_on(get_tray())
        tray = get_tray()
        left_p = near(bowls(), tray.pos).pos

    # Stack the right bowl on the left bowl (check first, then act).
    for _ in range(3):
        tray = get_tray()
        if stacked(tray):
            break
        bs = bowls()
        left = near(bs, left_p)
        others = [o for o in bs if d2(o, left.pos) > 1e-6 or
                  abs(o.pos[2] - left.pos[2]) > 1e-6]
        if not others:
            break
        right = near(others, right_p)
        pick(right)
        robot.place_on(near(bowls(), left_p))
        bs = bowls()
        bot = min(bs, key=lambda o: o.pos[2] + d2(o, left_p))
        left_p = bot.pos
        rest = [o for o in bs if o is not bot and d2(o, bot.pos) > 0.003]
        if rest:
            right_p = near(rest, right_p).pos
