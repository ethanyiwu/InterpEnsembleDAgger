def program(robot):
    objs = robot.objects()
    bowls = sorted(
        (o for o in objs if "bowl" in o.description.lower() and "black" in o.description.lower()),
        key=lambda o: o.pos[1],
    )
    bowl = bowls[-1]
    trays = [o for o in objs if "tray" in o.description.lower()]
    tray = trays[0] if trays else max(
        (o for o in objs if o is not bowl),
        key=lambda o: o.size[0] * o.size[1],
    )
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(tray)
