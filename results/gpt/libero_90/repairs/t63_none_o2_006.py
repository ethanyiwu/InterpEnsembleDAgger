def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    left_pos = tuple(left.pos)
    tray_xy = tuple(tray.pos[:2])

    robot.grasp(right)
    robot.place_on(tray)

    for attempt in range(2):
        bowls = [o for o in robot.objects() if o.category == "bowl"]
        left = min(bowls, key=lambda o: math.dist(o.pos, left_pos))
        right = min((o for o in bowls if o is not left),
                    key=lambda o: math.dist(o.pos[:2], tray_xy))
        in_tray = all(abs(right.pos[i] - tray_xy[i]) <= tray.size[i] / 2
                      for i in range(2))
        if in_tray or attempt:
            break
        robot.grasp(right)
        robot.place_at(*tray_xy)

    robot.grasp(left)
    if in_tray:
        robot.place_on(right)
    else:
        robot.place_at(*tray_xy)
