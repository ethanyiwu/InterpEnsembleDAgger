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
    lx, ly = left.pos[0], left.pos[1]

    def split():
        bowls, tray = scene()
        top = min(bowls, key=lambda o: dist(o, lx, ly))
        rest = [b for b in bowls if b is not top] or bowls
        bottom = min(rest, key=lambda o: dist(o, tray.pos[0], tray.pos[1]))
        return top, bottom, tray

    # Put the right (bottom) bowl in the tray; retry only that bowl if needed
    robot.grasp(right)
    robot.place_on(tray)
    for _ in range(2):
        top, bottom, tray = split()
        if in_tray(bottom, tray):
            break
        robot.grasp(bottom)
        robot.place_on(tray)

    # Stack the left bowl (never moved) on the right bowl in the tray
    top, bottom, tray = split()
    robot.grasp(top)
    robot.place_on(bottom)
