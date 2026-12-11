def program(robot):
    def d(a, p):
        return math.hypot(a.pos[0] - p[0], a.pos[1] - p[1])

    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    tray = next(o for o in objs if o.category == "tray")

    # Park the left bowl in a clear spot so it doesn't interfere with the tray placement
    others = [o for o in objs if o is not left]
    cands = [(x / 100.0, y / 100.0) for x in range(-20, 21, 5) for y in range(-25, 11, 5)]
    park = max(cands, key=lambda p: min(d(o, p) - max(o.size[0], o.size[1]) / 2 for o in others))
    robot.grasp(left)
    robot.place_at(park[0], park[1])

    # Put the right bowl in the tray
    robot.grasp(right)
    robot.place_on(tray)

    # Stack the left bowl on the right bowl (now in the tray)
    objs = robot.objects()
    tray = next(o for o in objs if o.category == "tray")
    bowls = [o for o in objs if o.category == "bowl"]
    bottom = min(bowls, key=lambda o: d(o, tray.pos))
    top = min([b for b in bowls if b is not bottom], key=lambda o: d(o, park))
    robot.grasp(top)
    robot.place_on(bottom)
