def program(robot):
    def scene():
        objs = robot.objects()
        return [o for o in objs if o.category == "bowl"], next(o for o in objs if o.category == "tray")

    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    def in_tray(o, t):
        return abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2

    bowls, tray = scene()
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])

    # 1) Put the right (base) bowl into the tray first.
    for _ in range(3):
        try:
            robot.grasp(right)
            try:
                robot.place_on(tray)
            except Exception:
                robot.place_at(tray.pos[0], tray.pos[1])
            break
        except Exception:
            pass

    # 2) Re-identify bowls: base is the one in the tray, top is the other.
    bowls, tray = scene()
    base, top = right, left
    if len(bowls) >= 2:
        inside = [o for o in bowls if in_tray(o, tray)]
        if inside:
            base = min(inside, key=lambda o: d(o, tray))
            top = min([o for o in bowls if o is not base], key=lambda o: d(o, left))

    # 3) Stack the left bowl on the base bowl (now in the tray).
    for _ in range(3):
        try:
            robot.grasp(top)
            robot.place_on(base)
            break
        except Exception:
            pass
