def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    tray = next(o for o in objs if o.category == "tray")
    bowls.sort(key=lambda o: math.atan2(o.pos[1], o.pos[0]))
    right, left = bowls[0], bowls[-1]
    robot.grasp(right)
    robot.place_on(left)
    robot.grasp(left)
    robot.place_on(tray)
