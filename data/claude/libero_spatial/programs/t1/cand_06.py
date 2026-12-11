def program(robot):
    objs = robot.objects()
    ramekin = next(o for o in objs if "ramekin" in o.description.lower())
    plate = next(o for o in objs if "plate" in o.description.lower())
    bowls = [o for o in objs if "bowl" in o.description.lower() and o is not plate]
    black = [o for o in bowls if "black" in o.description.lower()]
    candidates = black or bowls
    rx, ry = ramekin.pos[0], ramekin.pos[1]
    bowl = sorted(candidates, key=lambda o: (o.pos[0] - rx) ** 2 + (o.pos[1] - ry) ** 2)[0]
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
