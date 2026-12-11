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

    def is_stacked(top, bot):
        return d2(top, bot.pos) < 0.04 ** 2 and top.pos[2] > bot.pos[2] + 0.01

    def stacked_in_tray():
        bs = sorted(bowls(), key=lambda o: o.pos[2])
        return in_tray(bs[0]) and is_stacked(bs[-1], bs[0])

    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def split():
        bs = bowls()
        right = min(bs, key=lambda o: d2(o, right_pos))
        return right, next(o for o in bs if o is not right)

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    right_pos = bs[0].pos

    # Preferred: put the left bowl in the tray, then stack the right bowl on it.
    moves = 0
    for _ in range(6):
        right, left = split()
        if not in_tray(left):
            if moves >= 3:
                break
            pick(left)
            t = tray()
            if moves % 2 == 0:
                robot.place_on(t)
            else:
                robot.place_at(t.pos[0], t.pos[1])
            moves += 1
            continue
        pick(right)
        robot.place_on(left)
        if stacked_in_tray():
            return
        bs = bowls()
        left = min(bs, key=lambda o: d2(o, tray().pos) - (1 if in_tray(o) else 0))
        right_pos = next(o for o in bs if o is not left).pos

    # Fallback: stack outside the tray, then carry the stack into the tray.
    right, left = split()
    if not is_stacked(right, left):
        pick(right)
        robot.place_on(left)
    for _ in range(3):
        if stacked_in_tray():
            return
        bot = min(bowls(), key=lambda o: o.pos[2])
        pick(bot)
        robot.place_on(tray())
