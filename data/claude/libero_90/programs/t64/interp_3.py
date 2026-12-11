def program(robot):
    objs = robot.objects()
    tray = next(o for o in objs if o.category == "tray")
    bowls = [o for o in objs if o.category == "bowl"]
    d = lambda o: math.hypot(o.pos[0] - tray.pos[0], o.pos[1] - tray.pos[1])
    bowls.sort(key=d)
    near, far = bowls[0], bowls[-1]
    robot.grasp(far)
    robot.place_on(near)
    robot.grasp(near)
    robot.place_on(tray)
