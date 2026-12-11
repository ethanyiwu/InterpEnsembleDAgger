def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def is_stacked(bs):
        a, b = bs[0], bs[-1]
        return len(bs) >= 2 and math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1]) < 0.06

    def to_tray(o, t, use_at):
        robot.grasp(o)
        if use_at:
            robot.place_at(t.pos[0], t.pos[1])
        else:
            robot.place_on(t)

    def stack(src, dst, use_at):
        robot.grasp(src)
        if use_at:
            robot.place_at(dst.pos[0], dst.pos[1])
        else:
            robot.place_on(dst)

    use_at = False
    stack_at = False
    fails = 0
    for _ in range(12):
        t = tray()
        bs = bowls()
        lo = min(bs, key=lambda o: o.pos[2])
        stacked = is_stacked(bs)
        inside = [o for o in bs if in_tray(o, t)]
        outside = [o for o in bs if not in_tray(o, t)]
        if stacked and not outside:
            break
        by_y = sorted(bs, key=lambda o: o.pos[1])
        right, left = by_y[0], by_y[-1]
        n_in = len(inside)
        try:
            if stacked:
                tray_move = True
                to_tray(lo, t, use_at)
            elif inside and outside:
                tray_move = False
                stack(outside[0], min(inside, key=lambda o: o.pos[2]), stack_at)
            elif inside or fails >= 2:
                tray_move = False
                stack(left, right, stack_at)
            else:
                tray_move = True
                to_tray(right, t, use_at)
        except PrimitiveError:
            continue
        t = tray()
        bs = bowls()
        if tray_move:
            if sum(1 for o in bs if in_tray(o, t)) <= n_in:
                use_at = not use_at
                fails += 1
        elif not is_stacked(bs):
            stack_at = not stack_at
