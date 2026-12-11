def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    bowl = min(bowls, key=lambda o: o.pos[1])
    tray = next(o for o in objs if o.category == "tray" or "tray" in o.description)
    for i in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if i == 2:
                raise
    robot.place_on(tray)
