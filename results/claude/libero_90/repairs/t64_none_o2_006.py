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
                return True
            except PrimitiveError:
                pass
        return False

    # left = larger y, right = smaller y
    bs = sorted(bowls(), key=lambda o: o.pos[1])
    left_pos, right_pos = bs[-1].pos, bs[0].pos

    def split_by(anchor_pos, anchor_is_left):
        bs = bowls()
        a = min(bs, key=lambda o: d2(o, anchor_pos))
        b = next(o for o in bs if o is not a)
        return (a, b) if anchor_is_left else (b, a)

    # Step 1: put the left bowl in the tray (right bowl stays put, use it as anchor).
    t = tray()
    targets = [None,
               (t.pos[0], t.pos[1]),
               (t.pos[0] - t.size[0] / 4, t.pos[1]),
               (t.pos[0] + t.size[0] / 4, t.pos[1])]
    for tgt in targets:
        left, right = split_by(right_pos, False)
        if in_tray(left):
            break
        if not pick(left):
            continue
        if tgt is None:
            robot.place_on(tray())
        else:
            robot.place_at(tgt[0], tgt[1])
    left, right = split_by(right_pos, False)
    left_pos = left.pos

    # Step 2: stack the right bowl on the left bowl.
    for i in range(4):
        if stacked_in_tray():
            return
        left, right = split_by(left_pos, True)
        if is_stacked(right, left):
            break
        if not pick(right):
            continue
        if i < 2:
            robot.place_on(left)
        else:
            robot.place_at(left.pos[0], left.pos[1])
        left, right = split_by(left_pos, True)
        left_pos = left.pos

    # Fallback: carry the stack into the tray.
    for i in range(3):
        if stacked_in_tray():
            return
        bot = min(bowls(), key=lambda o: o.pos[2])
        if not pick(bot):
            continue
        if i == 0:
            robot.place_on(tray())
        else:
            t = tray()
            robot.place_at(t.pos[0], t.pos[1])
