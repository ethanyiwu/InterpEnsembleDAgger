def program(robot):
    def scene():
        objs = robot.objects()
        return [o for o in objs if o.category == "bowl"], next(o for o in objs if o.category == "tray")

    def d(a, p):
        return math.hypot(a.pos[0] - p[0], a.pos[1] - p[1])

    def in_tray(o, t):
        return abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2

    def seg_d(p, a, b):
        ax, ay, bx, by = a[0], a[1], b[0], b[1]
        L = (bx - ax) ** 2 + (by - ay) ** 2 or 1e-9
        t = max(0.0, min(1.0, ((p[0] - ax) * (bx - ax) + (p[1] - ay) * (by - ay)) / L))
        return math.hypot(p[0] - ax - t * (bx - ax), p[1] - ay - t * (by - ay))

    bowls, tray = scene()
    lp = max(bowls, key=lambda o: o.pos[1]).pos
    rp = min(bowls, key=lambda o: o.pos[1]).pos
    cleared = False

    # 1) Put the right (base) bowl into the tray, verifying by re-scanning.
    for attempt in range(6):
        bowls, tray = scene()
        if any(in_tray(o, tray) for o in bowls):
            break
        right = min(bowls, key=lambda o: d(o, rp))
        others = [o for o in bowls if o is not right]
        if attempt >= 1 and not cleared and others:
            # Previous try failed: move the left bowl out of the path to the tray.
            cleared = True
            left = min(others, key=lambda o: d(o, lp))
            obst = [o for o in robot.objects() if o is not left]
            cands = [(left.pos[0] + dx, left.pos[1] + dy) for dx, dy in
                     [(0.15, 0), (-0.15, 0), (0.12, -0.12), (-0.12, -0.12), (0.12, 0.12), (-0.12, 0.12), (0, -0.15)]]
            def score(c):
                m = min(math.hypot(c[0] - o.pos[0], c[1] - o.pos[1]) - max(o.size[0], o.size[1]) / 2 for o in obst)
                return min(m, seg_d(c, right.pos, tray.pos) - 0.06)
            nx, ny = max(cands, key=score)
            try:
                robot.grasp(left)
                robot.place_at(nx, ny)
                lp = (nx, ny, lp[2])
            except Exception:
                pass
            continue
        try:
            robot.grasp(right)
            if attempt < 3:
                try:
                    robot.place_on(tray)
                except Exception:
                    robot.place_at(tray.pos[0], tray.pos[1])
            else:
                robot.place_at(tray.pos[0], tray.pos[1])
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
