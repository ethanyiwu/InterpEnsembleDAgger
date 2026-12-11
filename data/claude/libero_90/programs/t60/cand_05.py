def program(robot):
    objs = robot.objects()
    black_bowls = sorted(
        (o for o in objs if "black" in o.description and "bowl" in o.description),
        key=lambda o: -o.pos[1],
    )
    bowl = black_bowls[0]
    tray = max(
        (o for o in objs if o is not bowl and "tray" in (o.category + " " + o.description)),
        key=lambda o: o.size[0] * o.size[1],
    )
    attempts = 0
    while True:
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            attempts += 1
            if attempts >= 3:
                raise
    robot.place_on(tray)
