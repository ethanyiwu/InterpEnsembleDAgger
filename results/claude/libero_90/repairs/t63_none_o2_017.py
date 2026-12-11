def program(robot):
    def state():
        objs = robot.objects()
        t = next(o for o in objs if o.category == "tray")
        return t, sorted([o for o in objs if o.category == "bowl"], key=lambda o: o.pos[1])

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def is_stacked(bs):
        return len(bs) >= 2 and math.hypot(bs[0].pos[0] - bs[1].pos[0],
                                           bs[0].pos[1] - bs[1].pos[1]) < 0.08

    def put(dst, n):
        if n % 2 == 0:
            robot.place_on(dst)
        else:
            robot.place_at(dst.pos[0], dst.pos[1])

    _, b0 = state()
    spare = b0[-1].pos
    tries = {}
    for _ in range(15):
        t, bs = state()
        st = is_stacked(bs)
        inside = [o for o in bs if in_tray(o, t)]
        outside = [o for o in bs if not in_tray(o, t)]
        if st and not outside:
            break
        if st:
            mode = "move" if tries.get("move", 0) < 2 else "unstack"
        elif not inside:
            mode = "base"
        elif outside:
            mode = "onto"
        else:
            mode = "both"
        n = tries.get(mode, 0)
        tries[mode] = n + 1
        try:
            if mode == "move":
                robot.grasp(min(bs, key=lambda o: o.pos[2]))
                put(t, n)
            elif mode == "unstack":
                robot.grasp(max(bs, key=lambda o: o.pos[2]))
                robot.place_at(spare[0], spare[1])
            elif mode == "base":
                robot.grasp(bs[0] if n < 4 else bs[-1])
                put(t, n)
            elif mode == "onto":
                robot.grasp(outside[0])
                put(inside[0], n)
            else:
                robot.grasp(bs[-1])
                put(bs[0], n)
        except PrimitiveError:
            pass
