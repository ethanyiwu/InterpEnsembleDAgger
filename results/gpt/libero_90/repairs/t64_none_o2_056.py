def program(robot):
    import math

    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    left_pos = tuple(left.pos)

    robot.grasp(right)
    robot.place_on(left)

    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    left = min((o for o in objects if o.category == "bowl"),
               key=lambda o: math.dist(o.pos, left_pos))
    robot.grasp(left)
    robot.place_on(tray)

    if len(bowls) == 2:
        base, top = sorted((o for o in robot.objects() if o.category == "bowl"),
                           key=lambda o: math.dist(o.pos[:2], tray.pos[:2]))
        if math.dist(base.pos[:2], top.pos[:2]) > min(base.size[:2]) / 2:
            robot.grasp(top)
            robot.place_on(base)
