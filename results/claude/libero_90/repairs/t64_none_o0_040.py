def program(robot):
    def grasp(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return True
            except PrimitiveError:
                pass
        return False

    def d2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def scene():
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        return tray, [o for o in objs if o.category == "bowl"]

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def stacked(top, bot):
        rad = max(bot.size[0], bot.size[1]) / 2
        return d2(top.pos, bot.pos) < rad ** 2 and top.pos[2] > bot.pos[2] + 0.003

    tray, bowls = scene()
    tx, ty = tray.pos[0], tray.pos[1]
    bowls = sorted(bowls, key=lambda o: o.pos[1])
    if len(bowls) < 2:
        if bowls and grasp(bowls[0]):
            robot.place_at(tx, ty)
        return
    r, l = bowls[0], bowls[-1]
    init = [b.pos for b in bowls]

    # open-loop: left bowl to tray center, then right bowl onto the same spot
    if grasp(l):
        robot.place_at(tx, ty)
    if grasp(r):
        robot.place_at(tx, ty)

    # closed-loop repair only if perception actually updates
    for _ in range(3):
        tray, bs = scene()
        if len(bs) < 2 or sorted(b.pos for b in bs) == sorted(init):
            return
        bs = sorted(bs, key=lambda o: o.pos[2])
        bot, top = bs[0], bs[-1]
        if stacked(top, bot) and in_tray(bot, tray):
            return
        if not in_tray(bot, tray):
            if grasp(bot):
                robot.place_at(tray.pos[0], tray.pos[1])
        else:
            if grasp(top):
                robot.place_on(bot)
