def program(robot):
    import math

    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    left = bowls[-1]
    left_start = left.pos
    stationary = [o.pos for o in bowls[:-1]]
    tray = next(o for o in objects if o.category == "tray")

    for use_coordinates in (False, True, False, False):
        robot.grasp(left)
        if use_coordinates:
            robot.place_at(*tray.pos[:2])
        else:
            robot.place_on(tray)

        objects = robot.objects()
        bowls = [o for o in objects if o.category == "bowl"]
        tray = next(o for o in objects if o.category == "tray")
        right = min(bowls, key=lambda o: math.dist(o.pos, stationary[0]))
        left = max((o for o in bowls if o is not right),
                   key=lambda o: (min(math.dist(o.pos, p) for p in stationary),
                                  -math.dist(o.pos, left_start)))

        if all(abs(left.pos[i] - tray.pos[i]) <= tray.size[i] / 2
               for i in (0, 1)):
            robot.grasp(right)
            robot.place_on(left)
            return

    raise RuntimeError("The left bowl did not settle in the tray")
