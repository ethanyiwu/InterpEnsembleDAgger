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

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    right_p, left_p = bs[0].pos, bs[-1].pos

    # Put the left bowl in the tray (verify and retry).
    for _ in range(3):
        left = min(bowls(), key=lambda o: d2(o, left_p))
        pick(left)
        robot.place_on(get_tray())
        tray = get_tray()
        left = min(bowls(), key=lambda o: d2(o, tray.pos))
        left_p = left.pos
        if in_tray(left, tray):
            break

    # Stack the right bowl on the left bowl (verify and retry).
    for _ in range(3):
        tray = get_tray()
        left = min(bowls(), key=lambda o: d2(o, left_p))
        others = [o for o in bowls() if o is not left]
        right = min(others, key=lambda o: d2(o, right_p))
        pick(right)
        robot.place_on(left)
        tray = get_tray()
        bs = bowls()
        top = max(bs, key=lambda o: o.pos[2])
        bot = min(bs, key=lambda o: o.pos[2])
        if (top.pos[2] - bot.pos[2] > 0.01 and d2(top, bot.pos) < 0.003
                and in_tray(bot, tray)):
            break
        right_p = top.pos if d2(top, left_p) > 0.003 else right.pos
