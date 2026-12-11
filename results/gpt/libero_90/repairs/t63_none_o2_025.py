def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")

    left_pos = left.pos
    tray_xy = tray.pos[:2]
    if any(abs(p - t) > size / 2
           for p, t, size in zip(right.pos, tray_xy, tray.size)):
        robot.grasp(right)
        robot.place_on(tray)

        bowls = [o for o in robot.objects() if o.category == "bowl"]
        left = min(bowls, key=lambda o: math.dist(o.pos, left_pos))
        right = min((o for o in bowls if o is not left),
                    key=lambda o: math.dist(o.pos[:2], tray_xy))

    robot.grasp(left)
    robot.place_on(right)
