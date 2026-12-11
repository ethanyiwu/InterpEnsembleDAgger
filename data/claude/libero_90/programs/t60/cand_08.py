def program(robot):
    objs = robot.objects()
    bowls = sorted((o for o in objs if "black bowl" in o.description), key=lambda o: o.pos[1])
    bowl = bowls[-1]
    tray = [o for o in objs if "tray" in o.description.lower()][0]
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(tray)
