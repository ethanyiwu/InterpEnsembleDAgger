def program(robot):
    objs = robot.objects()
    ramekin = [o for o in objs if "ramekin" in o.description.lower()][0]
    plate = [o for o in objs if "plate" in o.description.lower() and o.category != "bowl"][0]
    bowls = [o for o in objs if "bowl" in o.description.lower() and "black" in o.description.lower()] or \
            [o for o in objs if "bowl" in o.description.lower()]
    rx, ry = ramekin.pos[0], ramekin.pos[1]
    bowl = sorted(bowls, key=lambda b: (b.pos[0] - rx) ** 2 + (b.pos[1] - ry) ** 2)[0]
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
