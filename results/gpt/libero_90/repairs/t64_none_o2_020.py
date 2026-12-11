def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    right_pos = tuple(right.pos)

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda o: math.dist(o.pos, right_pos))
    left = min((o for o in bowls if o is not right),
               key=lambda o: math.dist(o.pos[:2], tray.pos[:2]))
    left_on_tray = all(abs(left.pos[i] - tray.pos[i]) <= tray.size[i] / 2
                       for i in (0, 1))

    robot.grasp(right)
    robot.place_on(left if left_on_tray else tray)
