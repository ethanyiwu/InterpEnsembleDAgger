def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def is_stacked(bs):
        return len(bs) >= 2 and math.hypot(bs[0].pos[0] - bs[1].pos[0],
                                           bs[0].pos[1] - bs[1].pos[1]) < 0.06

    def put(src, dst, at):
        robot.grasp(src)
        if at:
            robot.place_at(dst.pos[0], dst.pos[1])
        else:
            robot.place_on(dst)

    use_at = False
    stack_at = False
    stack_fail = 0
    tray_first = False
    swap = False
    for _ in range(16):
        t = tray()
        bs = bowls()
        stacked = is_stacked(bs)
        inside = [o for o in bs if in_tray(o, t)]
        outside = [o for o in bs if not in_tray(o, t)]
        if stacked and not outside:
            break
        n_in = len(inside)
        move = False
        ok = True
        try:
            if stacked:
                move = True
                put(min(bs, key=lambda o: o.pos[2]), t, use_at)
            elif inside:
                if outside:
                    a, b = outside[0], min(inside, key=lambda o: o.pos[2])
                    src, dst = (b, a) if swap else (a, b)
                else:
                    src, dst = inside[0], inside[1]
                put(src, dst, stack_at)
            else:
                by_y = sorted(bs, key=lambda o: o.pos[1])
                if tray_first and not swap:
                    move = True
                    put(by_y[0], t, use_at)
                elif swap:
                    put(by_y[0], by_y[-1], stack_at)
                else:
                    put(by_y[-1], by_y[0], stack_at)
        except PrimitiveError:
            ok = False
        t = tray()
        bs = bowls()
        if move:
            if not ok or sum(1 for o in bs if in_tray(o, t)) <= n_in:
                use_at = not use_at
                stack_fail += 1
        elif not ok or not is_stacked(bs):
            stack_at = not stack_at
            stack_fail += 1
        if stack_fail >= 2:
            tray_first = True
        if stack_fail >= 5:
            swap = True
