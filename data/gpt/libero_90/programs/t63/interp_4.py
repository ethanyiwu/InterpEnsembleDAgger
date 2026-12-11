def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if "bowl" in o.description.lower()]
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    tray = next(o for o in objects
                if o.category == "tray" or "tray" in o.description.lower())
    robot.grasp(left)
    robot.place_on(right)
    robot.grasp(right)
    robot.place_on(tray)
