def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if "plate" in o.description)
    ramekin = next(o for o in objs if "ramekin" in o.description)
    bowls = [o for o in objs if "black bowl" in o.description]

    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    # A bowl between plate and ramekin minimizes the detour: d(plate,bowl)+d(bowl,ramekin)
    bowl = min(bowls, key=lambda b: d(plate, b) + d(b, ramekin) - d(plate, ramekin))

    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
