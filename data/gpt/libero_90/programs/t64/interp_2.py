def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"]
    right = min(bowls, key=lambda o: o.pos[1] - o.size[1] / 2)
    left = max((o for o in bowls if o is not right),
               key=lambda o: o.pos[1] + o.size[1] / 2)
    tray = next(o for o in objects if o.category == "tray")
    robot.grasp(right)
    robot.place_on(left)
    robot.grasp(left)
    robot.place_on(tray)
