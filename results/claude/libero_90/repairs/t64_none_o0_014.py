def program(robot):
    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    objs = robot.objects()
    tray = next(o for o in objs if o.category == "tray")
    bowls = [o for o in objs if o.category == "bowl"]
    if len(bowls) < 2:
        if bowls:
            pick(bowls[0])
            robot.place_on(tray)
        return
    bowls = sorted(bowls, key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]

    # Step 1: put the left (bottom) bowl into the tray.
    pick(left)
    robot.place_on(tray)

    # Step 2: stack the right bowl onto the left bowl (now in the tray).
    bs = [o for o in robot.objects() if o.category == "bowl"]
    in_tray = [o for o in bs if d(o, tray) < 0.08]
    others = [o for o in bs if not in_tray or o is not in_tray[0]]
    r = min(others, key=lambda o: d(o, right)) if others else right
    pick(r)
    if in_tray:
        robot.place_on(in_tray[0])
    else:
        # Positions not refreshed: the left bowl sits at the tray center.
        robot.place_on(tray)
