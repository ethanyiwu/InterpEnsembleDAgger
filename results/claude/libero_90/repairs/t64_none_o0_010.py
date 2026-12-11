def program(robot):
    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def scene():
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        bowls = [o for o in objs if o.category == "bowl"]
        return tray, bowls

    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    def in_tray(o, t):
        return d(o, t) < max(t.size[0], t.size[1]) / 2

    def stacked(a, b):
        return d(a, b) < 0.03 and abs(a.pos[2] - b.pos[2]) > 0.005

    tray, bowls = scene()
    if len(bowls) >= 2:
        left = max(bowls, key=lambda o: o.pos[1])
        pick(left)
        robot.place_on(tray)

    for _ in range(4):
        tray, bowls = scene()
        if len(bowls) < 2:
            if bowls and not in_tray(bowls[0], tray):
                pick(bowls[0])
                robot.place_on(tray)
                continue
            break
        a, b = sorted(bowls, key=lambda o: d(o, tray))[:2]
        if in_tray(a, tray) and in_tray(b, tray) and stacked(a, b):
            break
        if not in_tray(a, tray):
            pick(a)
            robot.place_on(tray)
            continue
        base = a if in_tray(a, tray) and not stacked(a, b) else min((a, b), key=lambda o: o.pos[2])
        src = b if base is a else a
        pick(src)
        robot.place_on(base)
