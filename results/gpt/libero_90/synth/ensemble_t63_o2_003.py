def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    left_x, left_y, _ = left.pos
    tray_x, tray_y, _ = tray.pos

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    left = min(bowls, key=lambda o: (o.pos[0] - left_x)**2 + (o.pos[1] - left_y)**2)
    right = min((o for o in bowls if o is not left),
                key=lambda o: (o.pos[0] - tray_x)**2 + (o.pos[1] - tray_y)**2)
    robot.grasp(left)
    robot.place_on(right)
