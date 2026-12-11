def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    tray = next(o for o in objs if o.category == "tray")
    robot.grasp(right)
    robot.place_on(tray)
    objs = robot.objects()
    tray = next(o for o in objs if o.category == "tray")
    bowls = [o for o in objs if o.category == "bowl"]
    in_tray = min(bowls, key=lambda o: math.hypot(o.pos[0] - tray.pos[0], o.pos[1] - tray.pos[1]))
    other = max(bowls, key=lambda o: math.hypot(o.pos[0] - tray.pos[0], o.pos[1] - tray.pos[1]))
    robot.grasp(other)
    robot.place_on(in_tray)
