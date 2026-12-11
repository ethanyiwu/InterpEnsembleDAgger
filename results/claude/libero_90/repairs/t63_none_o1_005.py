def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    rx, ry = right.pos[0], right.pos[1]

    # Stack the left bowl on the right bowl
    robot.grasp(left)
    robot.place_on(right)

    # Pick up the bottom bowl (carrying the stack) and put it in the tray
    objs = robot.objects()
    tray = next(o for o in objs if o.category == "tray")
    bowls = [o for o in objs if o.category == "bowl"]
    near = [b for b in bowls if math.hypot(b.pos[0] - rx, b.pos[1] - ry) < 0.06] or bowls
    bottom = min(near, key=lambda o: (o.pos[2], math.hypot(o.pos[0] - rx, o.pos[1] - ry)))
    robot.grasp(bottom)
    robot.place_on(tray)
