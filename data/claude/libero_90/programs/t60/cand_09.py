def program(robot):
    objs = robot.objects()
    bowls = sorted((o for o in objs if "black bowl" in o.description.lower()), key=lambda o: -o.pos[1])
    bowl = bowls[0]
    trays = [o for o in objs if "tray" in o.description.lower() or o.category == "tray"]
    tray = max(trays, key=lambda o: o.size[0] * o.size[1])
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(tray)
