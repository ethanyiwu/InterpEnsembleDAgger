def program(robot):
    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right_pos = bowls[0].pos

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    right, *other_bowls = sorted(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: math.dist(o.pos, right_pos),
    )
    left_on_tray = min(other_bowls,
                       key=lambda o: math.dist(o.pos[:2], tray.pos[:2]))
    robot.grasp(right)
    robot.place_on(left_on_tray)
