def program(robot):
    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    bs = sorted([o for o in robot.objects() if o.category == "bowl"], key=lambda o: o.pos[1])
    right, left = bs[0], bs[-1]
    tray = next(o for o in robot.objects() if o.category == "tray")

    # Put the left (bottom) bowl in the tray first.
    pick(left)
    robot.place_on(tray)

    # Stack the right bowl onto the left bowl, which now sits at the tray's center.
    # Target the tray (fixed position) rather than the moved bowl, whose reported pose may be stale.
    pick(right)
    robot.place_on(tray)
