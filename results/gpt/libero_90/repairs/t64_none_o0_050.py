def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    right_pos = tuple(bowls[0].pos)
    stationary = [tuple(o.pos[:2]) for o in bowls[:-1]]

    def distance_xy(a, b):
        return (a[0] - b[0])**2 + (a[1] - b[1])**2

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    left = min(bowls, key=lambda o: (
        any(distance_xy(o.pos, p) < 1e-6 for p in stationary),
        distance_xy(o.pos, tray.pos),
    ))
    right = min((o for o in bowls if o is not left),
                key=lambda o: distance_xy(o.pos, right_pos))
    robot.grasp(right)
    robot.place_on(left)
