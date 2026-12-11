def program(robot):
    def scene():
        objs = robot.objects()
        return [o for o in objs if o.category == "bowl"], next(o for o in objs if o.category == "tray")

    def dist(o, x, y):
        return math.hypot(o.pos[0] - x, o.pos[1] - y)

    def in_tray(o, t):
        return dist(o, t.pos[0], t.pos[1]) < max(t.size[0], t.size[1]) / 2

    bowls, tray = scene()
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    track = [left.pos[0], left.pos[1]]

    def split():
        bowls, tray = scene()
        top = min(bowls, key=lambda o: dist(o, track[0], track[1]))
        rest = [b for b in bowls if b is not top] or bowls
        bottom = min(rest, key=lambda o: dist(o, tray.pos[0], tray.pos[1]))
        return top, bottom, tray

    # Put the right (bottom) bowl in the tray, varying the strategy on retries
    for k in range(5):
        top, bottom, tray = split()
        if in_tray(bottom, tray):
            break
        try:
            if k == 2 and top is not bottom:
                # Move the left bowl out of the way, keep tracking it
                nx, ny = bottom.pos[0] + 0.15, bottom.pos[1] - 0.05
                robot.grasp(top)
                robot.place_at(nx, ny)
                track[0], track[1] = nx, ny
                top, bottom, tray = split()
            robot.grasp(bottom)
            if k % 2 == 0:
                robot.place_on(tray)
            else:
                robot.place_at(tray.pos[0], tray.pos[1])
        except Exception:
            pass

    # Stack the left bowl on the right bowl in the tray
    for _ in range(3):
        top, bottom, tray = split()
        if top is not bottom and dist(top, bottom.pos[0], bottom.pos[1]) < 0.03 and top.pos[2] > bottom.pos[2] + 0.01:
            break
        try:
            robot.grasp(top)
            robot.place_on(bottom)
        except Exception:
            pass
