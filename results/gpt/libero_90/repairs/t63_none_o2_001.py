def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    original_positions = {o.pos for o in bowls}

    robot.grasp(right)
    robot.place_on(tray)
    right = min(
        (o for o in robot.objects()
         if o.category == "bowl" and o.pos not in original_positions),
        key=lambda o: sum((o.pos[i] - tray.pos[i]) ** 2 for i in (0, 1)),
        default=right,
    )
    robot.grasp(left)
    robot.place_on(right)
