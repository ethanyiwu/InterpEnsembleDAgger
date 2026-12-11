def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    left_pos = tuple(bowls[-1].pos)
    tray = next(o for o in objects if o.category == "tray")

    robot.grasp(bowls[0])
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    left = min(bowls, key=lambda o: math.dist(o.pos, left_pos))
    right = min((o for o in bowls if o is not left),
                key=lambda o: math.dist(o.pos, tray.pos))
    robot.grasp(left)
    robot.place_on(right)
