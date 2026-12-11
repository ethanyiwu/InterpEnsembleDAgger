def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    stack_pos = tuple(right.pos)

    robot.grasp(left)
    robot.place_on(right)
    robot.grasp(right)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    in_tray = [o for o in bowls if all(
        abs(o.pos[i] - tray.pos[i]) <= tray.size[i] / 2 for i in (0, 1)
    )]
    if len(in_tray) == 1:
        right = in_tray[0]
        left = min((o for o in bowls if o is not right),
                   key=lambda o: sum((a - b)**2 for a, b in zip(o.pos, stack_pos)))
        robot.grasp(left)
        robot.place_on(right)
