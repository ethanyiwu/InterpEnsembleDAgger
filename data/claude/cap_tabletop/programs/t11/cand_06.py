def program(robot):
    objs = robot.objects()
    red = [o for o in objs if "red" in o.description.lower() and "block" in o.description.lower()][0]
    bx, by = red.pos[0], red.pos[1]
    best, best_d = None, float("inf")
    for o in objs:
        if "bowl" in o.description.lower():
            d = (o.pos[0] - bx) ** 2 + (o.pos[1] - by) ** 2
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
