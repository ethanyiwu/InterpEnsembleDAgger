def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"]
    right_pos = tuple(min(bowls, key=lambda o: o.pos[1]).pos)
    left = max(bowls, key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    tray_xy = tuple(tray.pos[:2])

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda o: math.dist(o.pos, right_pos))
    left = min((o for o in bowls if o is not right),
               key=lambda o: math.dist(o.pos[:2], tray_xy))
    robot.grasp(right)
    robot.place_on(left)
