def program(robot):
    objs = robot.objects()
    red = [o for o in objs if o.description.lower().split()[0] == "red" and "block" in o.description.lower()][0]
    bowls = sorted((o for o in objs if "bowl" in o.description.lower()),
                   key=lambda b: (b.pos[0] - red.pos[0]) ** 2 + (b.pos[1] - red.pos[1]) ** 2)
    target = bowls[0]
    for attempt in range(3):
        try:
            robot.grasp(red)
            break
        except Exception:
            if attempt == 2:
                raise
    robot.place_on(target)
