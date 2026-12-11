def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")

    if any(abs(right.pos[i] - tray.pos[i]) > tray.size[i] / 2
           for i in range(2)):
        left_start = tuple(left.pos)
        robot.grasp(right)
        robot.place_on(tray)

        bowls = [o for o in robot.objects() if o.category == "bowl"]
        left = min(bowls, key=lambda o: sum((o.pos[i] - left_start[i]) ** 2
                                           for i in range(3)))
        right = min((o for o in bowls if o is not left),
                    key=lambda o: sum((o.pos[i] - tray.pos[i]) ** 2
                                      for i in range(2)))

    robot.grasp(left)
    robot.place_on(right)
