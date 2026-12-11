def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if {"black", "bowl"} <= set(o.description.lower().split())]
    bowls.sort(key=lambda o: o.pos[1], reverse=True)
    tray = next(o for o in objects if "tray" in o.description.lower())
    robot.grasp(bowls[0])
    robot.place_on(tray)
