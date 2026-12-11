def program(robot):
    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def dist(a, p):
        return math.hypot(a.pos[0] - p[0], a.pos[1] - p[1])

    def in_tray(o, tray):
        return (abs(o.pos[0] - tray.pos[0]) < tray.size[0] / 2
                and abs(o.pos[1] - tray.pos[1]) < tray.size[1] / 2)

    def scene():
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        return tray, [o for o in objs if o.category == "bowl"]

    tray, bowls = scene()
    if len(bowls) < 2:
        if bowls:
            pick(bowls[0])
            robot.place_on(tray)
        return
    bowls = sorted(bowls, key=lambda o: o.pos[1])
    right_p, left_p = bowls[0].pos, bowls[-1].pos

    # Step 1: put the left bowl into the tray (verify, retry).
    for attempt in range(3):
        tray, bs = scene()
        if any(in_tray(o, tray) for o in bs):
            break
        zmin = min(o.pos[2] for o in bs)
        top = max(bs, key=lambda o: o.pos[2])
        target = top if top.pos[2] > zmin + 0.02 else min(bs, key=lambda o: dist(o, left_p))
        pick(target)
        if attempt == 0:
            robot.place_on(tray)
        else:
            robot.place_at(tray.pos[0], tray.pos[1])

    # Step 2: stack the remaining bowl on the bowl in the tray (verify, retry).
    for _ in range(3):
        tray, bs = scene()
        inside = [o for o in bs if in_tray(o, tray)]
        outside = [o for o in bs if not in_tray(o, tray)]
        if not outside:
            break
        base = min(inside, key=lambda o: o.pos[2]) if inside else min(bs, key=lambda o: dist(o, tray.pos))
        mover = min([o for o in outside if o is not base] or outside, key=lambda o: dist(o, right_p))
        pick(mover)
        robot.place_on(base)
