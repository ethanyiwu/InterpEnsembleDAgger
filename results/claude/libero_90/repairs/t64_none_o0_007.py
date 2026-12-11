def program(robot):
    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def dist2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    objs = robot.objects()
    tray = next(o for o in objs if o.category == "tray")
    bs = sorted([o for o in objs if o.category == "bowl"], key=lambda o: o.pos[1])
    right, left = bs[0], bs[-1]

    # Put the left bowl in the tray.
    pick(left)
    robot.place_on(tray)

    # Re-query the scene so we use the left bowl's current position (now in the tray).
    objs = robot.objects()
    tray = next(o for o in objs if o.category == "tray")
    bowls = [o for o in objs if o.category == "bowl"]
    left_now = min(bowls, key=lambda o: dist2(o.pos, tray.pos))
    right_now = min([o for o in bowls if o is not left_now] or bowls,
                    key=lambda o: dist2(o.pos, right.pos))

    # Stack the right bowl on the left bowl.
    pick(right_now)
    robot.place_on(left_now)
