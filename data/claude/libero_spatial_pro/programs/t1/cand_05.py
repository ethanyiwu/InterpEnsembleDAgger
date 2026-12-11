def program(robot):
    objs = robot.objects()
    ramekin = next(o for o in objs if "ramekin" in o.description.lower())
    plate = next(o for o in objs if "plate" in o.description.lower() and o.category == "plate")
    bowls = [o for o in objs if "bowl" in o.description.lower() and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in objs if "bowl" in o.description.lower()]
    rx, ry = ramekin.pos[0], ramekin.pos[1]
    bowl = sorted(bowls, key=lambda b: (b.pos[0] - rx) ** 2 + (b.pos[1] - ry) ** 2)[0]
    attempts = 0
    while attempts < 3:
        attempts += 1
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            pass
    robot.place_on(plate)
