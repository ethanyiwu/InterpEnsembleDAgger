def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    left_pos = tuple(left.pos)
    tray = next(o for o in objects if o.category == "tray")
    x, y, _ = tray.pos
    width, depth, _ = tray.size

    for use_tray_center in (False, True):
        robot.grasp(right)
        if use_tray_center:
            robot.place_at(x, y)
        else:
            robot.place_on(tray)

        bowls = [o for o in robot.objects() if o.category == "bowl"]
        left = min(bowls, key=lambda o: math.dist(o.pos, left_pos))
        right = min((o for o in bowls if o is not left),
                    key=lambda o: math.dist(o.pos, tray.pos))
        if abs(right.pos[0] - x) <= width / 2 and abs(right.pos[1] - y) <= depth / 2:
            break

    robot.grasp(left)
    robot.place_on(right)
