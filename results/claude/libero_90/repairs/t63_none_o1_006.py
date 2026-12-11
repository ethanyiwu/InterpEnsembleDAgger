def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    tray = next(o for o in objs if o.category == "tray")
    lx, ly = left.pos[0], left.pos[1]

    # Put the right (bottom) bowl in the tray first
    robot.grasp(right)
    robot.place_on(tray)

    # Then stack the left bowl on the right bowl (now in the tray)
    objs = robot.objects()
    tray = next(o for o in objs if o.category == "tray")
    bowls = [o for o in objs if o.category == "bowl"]
    tx, ty = tray.pos[0], tray.pos[1]
    bi = min(range(len(bowls)), key=lambda i: math.hypot(bowls[i].pos[0] - tx, bowls[i].pos[1] - ty))
    bottom = bowls[bi]
    rest = [b for i, b in enumerate(bowls) if i != bi] or bowls
    top = min(rest, key=lambda o: math.hypot(o.pos[0] - lx, o.pos[1] - ly))
    robot.grasp(top)
    robot.place_on(bottom)
