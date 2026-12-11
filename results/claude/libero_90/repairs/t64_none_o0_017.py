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
    left_p = left.pos

    # Step 1: stack the right bowl on the left bowl on the table.
    pick(right)
    robot.place_on(left)

    # Step 2: carry the stack (grasp the bottom bowl) into the tray.
    bs = [o for o in robot.objects() if o.category == "bowl"]
    near = [o for o in bs if dist(o, left_p) < 0.06] or bs
    bottom = min(near, key=lambda o: (o.pos[2], dist(o, left_p)))
    pick(bottom)
    robot.place_on(tray)
