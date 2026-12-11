def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if "black" in o.description.lower() and "bowl" in o.description.lower()]
    bowl = sorted(bowls, key=lambda o: o.pos[1])[-1]
    tray = next(o for o in objects if "tray" in o.description.lower())
    robot.grasp(bowl)
    robot.place_on(tray)
