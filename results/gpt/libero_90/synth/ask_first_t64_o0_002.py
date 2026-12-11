def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right_pos = bowls[0].pos
    tray = next(o for o in objects if o.category == "tray")
    tray_x, tray_y, _ = tray.pos

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda o: sum(
        (a - b) ** 2 for a, b in zip(o.pos, right_pos)))
    left = min((o for o in bowls if o is not right),
               key=lambda o: (o.pos[0] - tray_x) ** 2 + (o.pos[1] - tray_y) ** 2)
    robot.grasp(right)
    robot.place_on(left)
