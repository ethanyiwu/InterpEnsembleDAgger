def program(robot):
    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def dist(a, p):
        return math.hypot(a.pos[0] - p[0], a.pos[1] - p[1])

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
    right_p = right.pos

    # Step 1: put the left (bottom) bowl into the tray.
    pick(left)
    robot.place_on(tray)

    # Step 2: the right bowl hasn't moved; identify it by its original position.
    bs = [o for o in robot.objects() if o.category == "bowl"]
    top = min(bs, key=lambda o: dist(o, right_p))
    others = [o for o in bs if o is not top]
    bottom = min(others, key=lambda o: dist(o, tray.pos)) if others else left
    pick(top)
    robot.place_on(bottom)
