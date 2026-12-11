def program(robot):
    import math

    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right_start = tuple(bowls[0].pos)
    tray = next(o for o in objects if o.category == "tray")

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda o: math.dist(o.pos, right_start))
    left = min((o for o in bowls if o is not right),
               key=lambda o: math.dist(o.pos[:2], tray.pos[:2]))

    robot.grasp(right)
    robot.place_on(left)
