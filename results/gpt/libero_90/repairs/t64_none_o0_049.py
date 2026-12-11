def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    right_pos = bowls[0].pos
    stationary = {o.pos[:2] for o in bowls[:-1]}
    x, y, _ = tray.pos

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    bottom = min(bowls, key=lambda o: (
        o.pos[:2] in stationary, (o.pos[0] - x)**2 + (o.pos[1] - y)**2
    ))
    right = min((o for o in bowls if o is not bottom),
                key=lambda o: sum((a - b)**2 for a, b in zip(o.pos, right_pos)))
    robot.grasp(right)
    robot.place_on(bottom)
