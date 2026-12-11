def program(robot):
    def scene():
        objs = robot.objects()
        return [o for o in objs if o.category == "bowl"], next(o for o in objs if o.category == "tray")

    def d(a, p):
        return math.hypot(a.pos[0] - p[0], a.pos[1] - p[1])

    def in_tray(o, t):
        return abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2

    bowls, tray = scene()
    lp = max(bowls, key=lambda o: o.pos[1]).pos
    rp = min(bowls, key=lambda o: o.pos[1]).pos

    # 1) Put the right (base) bowl into the tray, verifying by re-scanning.
    for attempt in range(5):
        bowls, tray = scene()
        if any(in_tray(o, tray) for o in bowls):
            break
        right = min(bowls, key=lambda o: d(o, rp))
        try:
            robot.grasp(right)
            try:
                robot.place_on(tray)
            except Exception:
                robot.place_at(tray.pos[0], tray.pos[1])
        except Exception:
            # Clear the left bowl out of the way, then retry.
            if attempt == 1 and len(bowls) >= 2:
                try:
                    left = min([o for o in bowls if o is not right], key=lambda o: d(o, lp))
                    robot.grasp(left)
                    nx, ny = left.pos[0], left.pos[1] + 0.08
                    robot.place_at(nx, ny)
                    lp = (nx, ny, lp[2])
                except Exception:
                    pass

    # 2) Stack the left bowl on the base bowl in the tray, verifying the result.
    for _ in range(4):
        bowls, tray = scene()
        inside = [o for o in bowls if in_tray(o, tray)]
        if not inside or len(bowls) < 2:
            break
        base = min(inside, key=lambda o: o.pos[2])
        base = min([o for o in inside if o.pos[2] <= base.pos[2] + 0.01], key=lambda o: d(o, tray.pos))
        others = [o for o in bowls if o is not base]
        top = min(others, key=lambda o: d(o, lp))
        if in_tray(top, tray) and d(top, base.pos) < 0.05 and top.pos[2] > base.pos[2] + 0.005:
            break
        try:
            robot.grasp(top)
            robot.place_on(base)
        except Exception:
            pass
