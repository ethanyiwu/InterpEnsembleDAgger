def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    lx, ly = left.pos[:2]
    tx, ty = tray.pos[:2]

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    left = min(bowls, key=lambda o: (o.pos[0] - lx)**2 + (o.pos[1] - ly)**2)
    right = min((o for o in bowls if o is not left),
                key=lambda o: (o.pos[0] - tx)**2 + (o.pos[1] - ty)**2)
    robot.grasp(left)
    robot.place_on(right)
