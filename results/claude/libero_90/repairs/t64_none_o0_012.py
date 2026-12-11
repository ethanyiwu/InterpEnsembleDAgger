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

    def in_tray(o, tray):
        return (abs(o.pos[0] - tray.pos[0]) < tray.size[0] / 2
                and abs(o.pos[1] - tray.pos[1]) < tray.size[1] / 2)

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
    rpos, lpos = right.pos, left.pos

    def current():
        bs = [o for o in robot.objects() if o.category == "bowl"]
        r = min(bs, key=lambda o: math.hypot(o.pos[0] - rpos[0], o.pos[1] - rpos[1]))
        rest = [o for o in bs if o is not r]
        l = min(rest, key=lambda o: math.hypot(o.pos[0] - lpos[0], o.pos[1] - lpos[1]))
        return r, l

    # Step 1: put the left (bottom) bowl into the tray first.
    for _ in range(3):
        r, l = current()
        if in_tray(l, tray):
            break
        pick(l)
        robot.place_on(tray)
        lpos = tray.pos

    # Step 2: stack the right bowl onto the left bowl (now in the tray).
    for _ in range(3):
        bs = [o for o in robot.objects() if o.category == "bowl"]
        l = min(bs, key=lambda o: d(o, tray))
        others = [o for o in bs if o is not l]
        r = min(others, key=lambda o: math.hypot(o.pos[0] - rpos[0], o.pos[1] - rpos[1]))
        if d(r, l) < 0.04 and r.pos[2] > l.pos[2]:
            break
        pick(r)
        robot.place_on(l)
        rpos = l.pos
