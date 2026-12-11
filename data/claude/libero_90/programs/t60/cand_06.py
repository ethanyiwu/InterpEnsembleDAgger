def program(robot):
    objs = robot.objects()
    black_bowls = sorted(
        (o for o in objs if "bowl" in o.description.lower() and "black" in o.description.lower()),
        key=lambda o: -o.pos[1],
    )
    target = black_bowls[0]
    trays = [o for o in objs if "tray" in (o.category + " " + o.description).lower()]
    tray = max(trays, key=lambda o: o.size[0] * o.size[1])
    for attempt in range(3):
        try:
            robot.grasp(target)
            break
        except Exception:
            if attempt == 2:
                raise
    robot.place_on(tray)
