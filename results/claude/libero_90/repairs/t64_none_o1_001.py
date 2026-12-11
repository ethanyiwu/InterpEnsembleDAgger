def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    right, left = bs[0], bs[-1]

    # Put the left (bottom) bowl in the tray first.
    pick(left)
    robot.place_on(tray())

    # Re-query fresh positions: the bowl now in the tray is the left one.
    t = tray()
    cur = bowls()
    left_now = min(cur, key=lambda o: math.hypot(o.pos[0] - t.pos[0], o.pos[1] - t.pos[1]))
    right_now = next(o for o in cur if o is not left_now)

    # Stack the right bowl on the left bowl (now in the tray).
    pick(right_now)
    robot.place_on(left_now)
