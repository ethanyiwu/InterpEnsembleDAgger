def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    bowl = max(bowls, key=lambda o: o.pos[1] + o.size[1] / 2)
    tray = next(o for o in objs if o.category == "tray")
    robot.grasp(bowl)
    robot.place_on(tray)
