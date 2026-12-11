def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"]
    right = min(bowls, key=lambda o: o.pos[1])
    left = max(bowls, key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    x, y = right.pos[:2]

    robot.grasp(right)
    robot.place_on(left)
    robot.grasp(right)
    robot.place_at(x, y)
    robot.grasp(left)
    robot.place_on(tray)
    robot.grasp(right)
    robot.place_on(left)
