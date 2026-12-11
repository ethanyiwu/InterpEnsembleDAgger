def program(robot):
    def grasp(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return True
            except PrimitiveError:
                pass
        return False

    def d2(a, b):
        return (a.pos[0] - b.pos[0]) ** 2 + (a.pos[1] - b.pos[1]) ** 2

    objs = robot.objects()
    tray = next(o for o in objs if o.category == "tray")
    bowls = sorted([o for o in objs if o.category == "bowl"], key=lambda o: o.pos[1])
    if len(bowls) < 2:
        if bowls and grasp(bowls[0]):
            robot.place_on(tray)
        return
    right, left = bowls[0], bowls[-1]

    # Put the left (bottom) bowl in the tray first.
    if not grasp(left):
        return
    robot.place_on(tray)

    # Re-locate the left bowl (now the bowl closest to the tray, not the right one).
    objs = robot.objects()
    tray = next(o for o in objs if o.category == "tray")
    cur = [o for o in objs if o.category == "bowl"]
    right_now = min(cur, key=lambda o: (o.pos[0] - right.pos[0]) ** 2 + (o.pos[1] - right.pos[1]) ** 2)
    others = [o for o in cur if o is not right_now] or cur
    left_now = min(others, key=lambda o: d2(o, tray))

    # Stack the right bowl on the left bowl inside the tray.
    if not grasp(right_now):
        return
    robot.place_on(left_now)
