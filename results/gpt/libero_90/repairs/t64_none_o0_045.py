def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right_pos = tuple(bowls[0].pos)
    tray = next(o for o in objects if o.category == "tray")

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    bowls = [o for o in objects if o.category == "bowl"]
    right = min(bowls, key=lambda o: math.dist(o.pos, right_pos))
    base = min((o for o in bowls if o is not right),
               key=lambda o: math.dist(o.pos[:2], tray.pos[:2]))
    robot.grasp(right)
    robot.place_on(base)
