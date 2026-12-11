def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    left = bowls[-1]
    stationary = [b.pos for b in bowls[:-1]]
    tray = next(o for o in objects if o.category == "tray")

    for offset in (None, (0, 0), None, (1, 0), (-1, 0), (0, 1), (0, -1),
                   (1, 1), (1, -1), (-1, 1), (-1, -1)):
        robot.grasp(left)
        if offset is None:
            robot.place_on(tray)
        else:
            robot.place_at(*(tray.pos[i] + offset[i] * 0.45 *
                             max(0, tray.size[i] - left.size[i])
                             for i in (0, 1)))

        objects = robot.objects()
        tray = next(o for o in objects if o.category == "tray")
        bowls = [o for o in objects if o.category == "bowl"]
        right = min(bowls, key=lambda b: math.dist(b.pos, stationary[0]))
        bowls.remove(right)
        for pos in stationary[1:]:
            bowls.remove(min(bowls, key=lambda b: math.dist(b.pos, pos)))
        left = bowls[0]

        if all(abs(left.pos[i] - tray.pos[i]) <= tray.size[i] / 2
               for i in (0, 1)):
            robot.grasp(right)
            robot.place_on(left)
            return

    raise RuntimeError("The left bowl did not land in the tray")
