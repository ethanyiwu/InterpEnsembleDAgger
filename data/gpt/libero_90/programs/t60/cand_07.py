def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if {"black", "bowl"}.issubset(o.description.lower().split())]
    bowls.sort(key=lambda o: o.pos[1], reverse=True)
    tray = next(o for o in objects
                if o.category == "tray" or "tray" in o.description.lower().split())
    robot.grasp(bowls[0])
    robot.place_on(tray)
