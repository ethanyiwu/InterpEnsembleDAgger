def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]
    bowl = max(bowls, key=lambda o: o.pos[1])
    tray = next(o for o in objs if o.category == "tray" or "tray" in o.description.lower())
    for _ in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            continue
    else:
        robot.grasp(bowl)
    robot.place_on(tray)
