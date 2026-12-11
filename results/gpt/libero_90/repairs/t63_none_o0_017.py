def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left_pos = bowls[0], tuple(bowls[-1].pos)
    tray = next(o for o in objects if o.category == "tray")

    robot.grasp(right)
    robot.place_on(tray)

    robot.grasp(min((o for o in robot.objects() if o.category == "bowl"),
                    key=lambda o: math.dist(o.pos, left_pos)))
    robot.place_on(min((o for o in robot.objects() if o.category == "bowl"),
                       key=lambda o: math.dist(o.pos, tray.pos)))
