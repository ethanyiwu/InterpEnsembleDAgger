def program(robot):
    def state():
        objs = robot.objects()
        t = next(o for o in objs if o.category == "tray")
        return t, [o for o in objs if o.category == "bowl"]

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def is_stacked(bs):
        return len(bs) >= 2 and math.hypot(bs[0].pos[0] - bs[1].pos[0],
                                           bs[0].pos[1] - bs[1].pos[1]) < 0.07

    def key(o):
        return None if o is None else (round(o.pos[0], 2), round(o.pos[1], 2))

    failed = set()
    for _ in range(12):
        t, bs = state()
        inside = [o for o in bs if in_tray(o, t)]
        outside = [o for o in bs if not in_tray(o, t)]
        if not outside and is_stacked(bs):
            break
        by_y = sorted(bs, key=lambda o: o.pos[1])
        if is_stacked(bs):
            low = min(bs, key=lambda o: o.pos[2])
            cands = [(low, t), (low, None)]
        elif not inside:
            cands = [(by_y[-1], by_y[0]), (by_y[0], t), (by_y[0], None)]
        elif outside:
            cands = [(outside[0], inside[0])]
        else:
            cands = [(by_y[-1], by_y[0])]
        todo = [c for c in cands if (key(c[0]), key(c[1])) not in failed]
        src, dst = (todo or cands)[0]
        sig = (key(src), key(dst))
        try:
            robot.grasp(src)
            if dst is None:
                robot.place_at(t.pos[0], t.pos[1])
            else:
                robot.place_on(dst)
        except PrimitiveError:
            pass
        _, nbs = state()
        if any(math.hypot(b.pos[0] - src.pos[0], b.pos[1] - src.pos[1]) < 0.01
               and abs(b.pos[2] - src.pos[2]) < 0.01 for b in nbs):
            failed.add(sig)
