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
        return (abs(o.pos[0] - tray.pos[0]) < tray.size[0] / 2 + 0.01 and
                abs(o.pos[1] - tray.pos[1]) < tray.size[1] / 2 + 0.01)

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
    right_pos, left_pos = bowls[0].pos, bowls[-1].pos

    # Step 1: put the left bowl into the tray (verify, retry).
    for _ in range(3):
        tray, bs = scene()
        if any(in_tray(o, tray) for o in bs):
            break
        pick(min(bs, key=lambda o: dist(o, left_pos)))
        robot.place_on(tray)

    # Step 2: stack the other bowl on the bowl in the tray (verify, retry).
    for _ in range(3):
        tray, bs = scene()
        inside = [o for o in bs if in_tray(o, tray)]
        if not inside:
            pick(min(bs, key=lambda o: dist(o, left_pos)))
            robot.place_on(tray)
            continue
        base = min(inside, key=lambda o: o.pos[2])
        others = [o for o in bs if o is not base]
        if not others:
            return
        if any(dist(o, base.pos) < 0.05 and o.pos[2] > base.pos[2] + 0.005 for o in others):
            return
        pick(min(others, key=lambda o: dist(o, right_pos)))
        robot.place_on(base)
