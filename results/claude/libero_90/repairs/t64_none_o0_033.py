def program(robot):
    def grasp(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return True
            except PrimitiveError:
                pass
        return False

    def dp(o, p):
        return (o.pos[0] - p[0]) ** 2 + (o.pos[1] - p[1]) ** 2

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def scene():
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        return tray, [o for o in objs if o.category == "bowl"]

    def put_in_tray(i, tray):
        cx, cy = tray.pos[0], tray.pos[1]
        if i == 0:
            robot.place_on(tray)
        else:
            dx = [0.0, -0.05, 0.05, 0.0, 0.0][(i - 1) % 5]
            dy = [0.0, 0.0, 0.0, -0.03, 0.03][(i - 1) % 5]
            robot.place_at(cx + dx, cy + dy)

    tray, bowls = scene()
    bowls = sorted(bowls, key=lambda o: o.pos[1])
    if len(bowls) < 2:
        if bowls and grasp(bowls[0]):
            robot.place_on(tray)
        return
    right_p, left_p = bowls[0].pos, bowls[-1].pos

    def find():
        tray, bs = scene()
        r = min(bs, key=lambda o: dp(o, right_p))
        others = [o for o in bs if o is not r] or bs
        l = min(others, key=lambda o: (not in_tray(o, tray), dp(o, left_p)))
        return tray, r, l

    # Put the left (bottom) bowl in the tray, varying the placement strategy.
    placed = False
    for i in range(6):
        tray, r, l = find()
        if in_tray(l, tray):
            placed = True
            break
        if not grasp(l):
            return
        put_in_tray(i, tray)
        tray, r, l = find()
        left_p = l.pos
    if not placed:
        tray, r, l = find()
        if not in_tray(l, tray):
            return

    # Stack the right bowl on the left bowl, verifying the stack.
    for i in range(4):
        tray, r, l = find()
        if (dp(r, l.pos) < 0.04 ** 2 and r.pos[2] > l.pos[2] + 0.005
                and in_tray(l, tray)):
            return
        if not grasp(r):
            return
        if i % 2 == 0:
            robot.place_on(l)
        else:
            robot.place_at(l.pos[0], l.pos[1])
        tray, bs = scene()
        top = max(bs, key=lambda o: o.pos[2])
        right_p = top.pos
