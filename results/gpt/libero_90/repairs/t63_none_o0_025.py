def program(robot):
    from math import dist

    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"]
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    left_pos = left.pos
    stationary = [o.pos for o in bowls if o is not right]
    tray_xy = tray.pos[:2]

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    left = min(bowls, key=lambda o: dist(o.pos, left_pos))
    right = max(
        (o for o in bowls if o is not left),
        key=lambda o: (
            min(dist(o.pos, pos) for pos in stationary),
            -dist(o.pos[:2], tray_xy),
        ),
    )
    robot.grasp(left)
    robot.place_on(right)
