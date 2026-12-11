def program(robot):
    objects = sorted(robot.objects(), key=lambda o: o.pos[1], reverse=True)
    bowl = next(o for o in objects
                if {"black", "bowl"} <= set(o.description.lower().split()))
    tray = next(o for o in objects if o.category == "tray")
    robot.grasp(bowl)
    robot.place_on(tray)
