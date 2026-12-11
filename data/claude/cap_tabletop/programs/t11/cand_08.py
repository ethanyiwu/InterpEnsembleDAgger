def program(robot):
    objs = robot.objects()
    red = [o for o in objs if "block" in o.description.lower().split() and "red" in o.description.lower().split()][0]
    rx, ry = red.pos[0], red.pos[1]
    best, best_d = None, float("inf")
    for o in objs:
        if "bowl" in o.description.lower():
            d = (o.pos[0] - rx) ** 2 + (o.pos[1] - ry) ** 2
            if d < best_d:
                best, best_d = o, d
    for attempt in range(3):
        try:
            robot.grasp(red)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(best)
