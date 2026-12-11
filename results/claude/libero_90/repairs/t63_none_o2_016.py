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
                                           bs[0].pos[1] - bs[1].pos[1]) < 0.07

    tries = {}
    for _ in range(15):
        t, bs = state()
        st = is_stacked(bs)
        inside = [o for o in bs if in_tray(o, t)]
        outside = [o for o in bs if not in_tray(o, t)]
        if st and not outside:
            break
        if st:
            mode = "move"
        elif not inside:
            mode = "stack" if tries.get("stack", 0) < 3 else "first"
        else:
            mode = "onto"
        n = tries.get(mode, 0)
        tries[mode] = n + 1
        try:
            if mode == "move":
                robot.grasp(min(bs, key=lambda o: o.pos[2]))
                if n % 2 == 0:
                    robot.place_on(t)
                else:
                    robot.place_at(t.pos[0], t.pos[1])
            elif mode == "stack":
                robot.grasp(bs[-1])
                robot.place_on(bs[0])
            elif mode == "first":
                robot.grasp(bs[0])
                if n % 2 == 0:
                    robot.place_on(t)
                else:
                    robot.place_at(t.pos[0], t.pos[1])
            else:
                src = outside[0] if outside else bs[-1]
                dst = inside[0] if outside else bs[0]
                robot.grasp(src)
                if n % 2 == 0:
                    robot.place_on(dst)
                else:
                    robot.place_at(dst.pos[0], dst.pos[1])
        except PrimitiveError:
            pass
