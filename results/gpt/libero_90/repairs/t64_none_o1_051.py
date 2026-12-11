def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: o.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    right_pos, right_desc = right.pos, right.description
    left_desc = left.description
    tray = next(o for o in objects if o.category == "tray")
    tray_xy = tray.pos[:2]

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda o: (
        o.description != right_desc, math.dist(o.pos, right_pos)
    ))
    left = min((o for o in bowls if o is not right), key=lambda o: (
        o.description != left_desc, math.dist(o.pos[:2], tray_xy)
    ))
    robot.grasp(right)
    robot.place_on(left)
