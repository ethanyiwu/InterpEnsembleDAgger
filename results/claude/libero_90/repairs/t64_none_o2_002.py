def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d2(a, p):
        return (a.pos[0] - p[0]) ** 2 + (a.pos[1] - p[1]) ** 2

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
    right_pos = right.pos

    # Carrying a stacked pair is unreliable, so build the stack inside the tray.
    pick(left)
    robot.place_on(tray())

    # Re-query: positions are snapshots, so the moved bowl's old pos is stale.
    bs = bowls()
    right = min(bs, key=lambda o: d2(o, right_pos))
    left = min([o for o in bs if o is not right], key=lambda o: d2(o, tray().pos))
    pick(right)
    robot.place_on(left)
