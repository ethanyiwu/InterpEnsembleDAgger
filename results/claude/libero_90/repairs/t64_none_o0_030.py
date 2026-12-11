def program(robot):
    def grasp(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return True
            except PrimitiveError:
                pass
        return False

    objs = robot.objects()
    tray = next(o for o in objs if o.category == "tray")
    bowls = sorted([o for o in objs if o.category == "bowl"], key=lambda o: o.pos[1])
    if len(bowls) < 2:
        if bowls and grasp(bowls[0]):
            robot.place_on(tray)
        return
    right, left = bowls[0], bowls[-1]

    # Step 1: stack the right bowl on the left bowl (on the table).
    if not grasp(right):
        return
    robot.place_on(left)

    # Step 2: pick up the stacked bowls (by the bottom/left bowl) and put them in the tray.
    if not grasp(left):
        return
    robot.place_on(tray)
