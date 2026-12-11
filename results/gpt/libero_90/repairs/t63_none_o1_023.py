def program(robot):
    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    bowls = [o for o in objects if o.category == "bowl"]
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])

    robot.grasp(left)
    robot.place_on(right)
    robot.grasp(right)
    robot.place_on(tray)
