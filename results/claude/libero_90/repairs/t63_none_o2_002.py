def program(robot):
    objs = robot.objects()
    bowls = sorted([o for o in objs if o.category == "bowl"], key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objs if o.category == "tray")
    robot.grasp(right)
    robot.place_on(tray)
    # refresh positions after moving the right bowl
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    tray = next(o for o in objs if o.category == "tray")
    d = lambda o, p: math.hypot(o.pos[0] - p[0], o.pos[1] - p[1])
    right_now = min(bowls, key=lambda o: d(o, tray.pos))
    left_now = min([o for o in bowls if o is not right_now], key=lambda o: d(o, left.pos))
    robot.grasp(left_now)
    robot.place_on(right_now)
