def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"]
    right = min(bowls, key=lambda o: o.pos[1])
    left_pos = max(reversed(bowls), key=lambda o: o.pos[1]).pos
    tray = next(o for o in objects if o.category == "tray")

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    left = min(bowls, key=lambda o: math.dist(o.pos, left_pos))
    base = min((o for o in bowls if o is not left),
               key=lambda o: math.dist(o.pos[:2], tray.pos[:2]))
    robot.grasp(left)
    robot.place_on(base)
