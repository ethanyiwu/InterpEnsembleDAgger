def program(robot):
    def scene():
        objs = robot.objects()
        return [o for o in objs if o.category == "bowl"], next(o for o in objs if o.category == "tray")

    def in_tray(o, t):
        return abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2

    bowls, tray = scene()
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    lx, ly = left.pos[0], left.pos[1]

    # Put the right (bottom) bowl in the tray first; retry if it landed elsewhere
    robot.grasp(right)
    robot.place_on(tray)
    for _ in range(2):
        bowls, tray = scene()
        if any(in_tray(b, tray) for b in bowls):
            break
        cand = max(bowls, key=lambda o: o.pos[2] * 10 + math.hypot(o.pos[0] - lx, o.pos[1] - ly))
        robot.grasp(cand)
        robot.place_on(tray)

    # Then stack the left bowl on the right bowl (now in the tray)
    bowls, tray = scene()
    tx, ty = tray.pos[0], tray.pos[1]
    bi = min(range(len(bowls)), key=lambda i: math.hypot(bowls[i].pos[0] - tx, bowls[i].pos[1] - ty))
    bottom = bowls[bi]
    rest = [b for i, b in enumerate(bowls) if i != bi] or bowls
    top = min(rest, key=lambda o: math.hypot(o.pos[0] - lx, o.pos[1] - ly))
    robot.grasp(top)
    robot.place_on(bottom)
