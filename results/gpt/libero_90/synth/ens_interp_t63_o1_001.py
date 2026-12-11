def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    top, base = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")

    robot.grasp(top)
    robot.place_on(base)
    robot.grasp(base)
    robot.place_on(tray)
