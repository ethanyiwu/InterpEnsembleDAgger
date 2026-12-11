def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d2(a, p):
        return (a.pos[0] - p[0]) ** 2 + (a.pos[1] - p[1]) ** 2

    def in_tray(o):
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.02
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.02)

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

    # Track bowls by position: left = larger y, right = smaller y.
    bs = sorted(bowls(), key=lambda o: o.pos[1])
    left_pos, right_pos = bs[-1].pos, bs[0].pos

    def split():
        bs = bowls()
        left = min(bs, key=lambda o: d2(o, left_pos))
        return left, next(o for o in bs if o is not left)

    # Step 1: put the left bowl in the tray.
    for _ in range(3):
        left, right = split()
        if in_tray(left):
            break
        pick(left)
        robot.place_on(tray())
        left_pos = min(bowls(), key=lambda o: d2(o, tray().pos)).pos

    # Step 2: stack the right bowl on the left bowl.
    for _ in range(3):
        if stacked_in_tray():
            return
        left, right = split()
        if is_stacked(right, left):
            break
        pick(right)
        robot.place_on(left)
        right_pos = right.pos

    # Fallback: carry the stack into the tray.
    for _ in range(3):
        if stacked_in_tray():
            return
        bot = min(bowls(), key=lambda o: o.pos[2])
        pick(bot)
        robot.place_on(tray())
