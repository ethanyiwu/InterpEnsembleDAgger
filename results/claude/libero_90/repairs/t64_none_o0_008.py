def program(robot):
    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def dist2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def scene():
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        bowls = [o for o in objs if o.category == "bowl"]
        return tray, bowls

    tray, bowls = scene()
    bs = sorted(bowls, key=lambda o: o.pos[1])
    right, left = bs[0], bs[-1]
    right_xy, left_xy = right.pos, left.pos

    # Put the left bowl in the tray (verify and retry).
    for _ in range(3):
        tray, bowls = scene()
        left_now = min(bowls, key=lambda o: dist2(o.pos, left_xy))
        if in_tray(left_now, tray):
            break
        pick(left_now)
        robot.place_on(tray)
        tray, bowls = scene()
        left_now = min(bowls, key=lambda o: dist2(o.pos, tray.pos))
        left_xy = left_now.pos

    # Stack the right bowl on the left bowl (verify and retry).
    for _ in range(3):
        tray, bowls = scene()
        left_now = min(bowls, key=lambda o: dist2(o.pos, left_xy))
        others = [o for o in bowls if o is not left_now]
        if not others:
            break
        right_now = min(others, key=lambda o: dist2(o.pos, right_xy))
        if (in_tray(right_now, tray) and dist2(right_now.pos, left_now.pos) < 0.03 ** 2
                and right_now.pos[2] > left_now.pos[2] + 0.005):
            break
        pick(right_now)
        robot.place_on(left_now)
        tray, bowls = scene()
        right_xy = max(bowls, key=lambda o: o.pos[2]).pos
