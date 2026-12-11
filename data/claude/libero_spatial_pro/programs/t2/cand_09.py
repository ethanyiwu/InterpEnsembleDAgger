def program(robot):
    objs = robot.objects()
    plate = min((o for o in objs if "plate" in o.description.lower()),
                key=lambda o: o.size[0] * o.size[1], default=None) or \
            next(o for o in objs if o.category == "plate")
    candidates = [o for o in objs if "bowl" in o.description.lower() and o is not plate]
    dark = [o for o in candidates if "black" in o.description.lower()]
    pool = dark or candidates
    target = sorted(pool, key=lambda o: o.pos[0] ** 2 + o.pos[1] ** 2)[0]
    attempts = 0
    while True:
        try:
            robot.grasp(target)
            break
        except PrimitiveError:
            attempts += 1
            if attempts >= 3:
                raise
    robot.place_on(plate)
