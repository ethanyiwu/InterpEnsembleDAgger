def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    rx, ry, rz = right.pos

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda o: (o.pos[0] - rx)**2
                + (o.pos[1] - ry)**2 + (o.pos[2] - rz)**2)
    tx, ty, _ = tray.pos
    left = min((o for o in bowls if o is not right),
               key=lambda o: (o.pos[0] - tx)**2 + (o.pos[1] - ty)**2)

    robot.grasp(right)
    robot.place_on(left)
