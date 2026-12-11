def program(robot):
    objs = robot.objects()
    ramekins = [o for o in objs if "ramekin" in o.description.lower()]
    plates = [o for o in objs if "plate" in o.description.lower()]
    plate = plates[0]
    candidates = [o for o in objs if "bowl" in o.description.lower() and o is not plate]
    black = [o for o in candidates if "black" in o.description.lower()]
    candidates = black or candidates

    def dist2(a, b):
        return (a.pos[0] - b.pos[0]) ** 2 + (a.pos[1] - b.pos[1]) ** 2

    best, best_d = None, float("inf")
    for bowl in candidates:
        for r in ramekins:
            dd = dist2(bowl, r)
            if dd < best_d:
                best, best_d = bowl, dd

    last_err = None
    for _ in range(3):
        try:
            robot.grasp(best)
            last_err = None
            break
        except PrimitiveError as e:
            last_err = e
    if last_err is not None:
        raise last_err
    robot.place_on(plate)
