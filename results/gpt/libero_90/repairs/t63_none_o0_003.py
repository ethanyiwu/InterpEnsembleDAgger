def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    stationary = [o.pos for o in bowls[1:]]
    left_pos = left.pos

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    left = min(bowls, key=lambda o: math.dist(o.pos, left_pos))
    right = max((o for o in bowls if o is not left),
                key=lambda o: min(math.dist(o.pos, p) for p in stationary))
    robot.grasp(left)
    robot.place_on(right)
