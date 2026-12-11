def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    right_pos, tray_xy = right.pos, tray.pos[:2]

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    top = min(bowls, key=lambda o: (
        o.description != right.description, math.dist(o.pos, right_pos)
    ))
    bottom = min((o for o in bowls if o is not top), key=lambda o: (
        o.description != left.description, math.dist(o.pos[:2], tray_xy)
    ))
    robot.grasp(top)
    robot.place_on(bottom)
