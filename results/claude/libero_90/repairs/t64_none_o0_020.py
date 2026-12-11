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
        r = max(tray.size[0], tray.size[1]) / 2 + 0.02
        return abs(o.pos[0] - tray.pos[0]) < r and abs(o.pos[1] - tray.pos[1]) < r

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
    right, left = bowls[0], bowls[-1]

    # Step 1: put the left bowl into the tray.
    pick(left)
    robot.place_on(tray)
    tray, bs = scene()
    if not any(in_tray(o, tray) for o in bs):
        pick(min(bs, key=lambda o: dist(o, left.pos)))
        robot.place_on(tray)
        tray, bs = scene()

    # Step 2: stack the right bowl on the bowl in the tray.
    base = min(bs, key=lambda o: dist(o, tray.pos))
    others = [o for o in bs if o is not base]
    mover = min(others, key=lambda o: dist(o, right.pos))
    pick(mover)
    robot.place_on(base)
    tray, bs = scene()
    base = min(bs, key=lambda o: dist(o, tray.pos))
    stacked = any(o is not base and dist(o, base.pos) < 0.05 and o.pos[2] > base.pos[2] + 0.005 for o in bs)
    if not stacked:
        others = [o for o in bs if o is not base and not in_tray(o, tray)]
        if others:
            pick(min(others, key=lambda o: dist(o, right.pos)))
            robot.place_on(base)
