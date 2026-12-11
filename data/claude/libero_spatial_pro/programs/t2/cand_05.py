def program(robot):
    objs = robot.objects()
    plate = [o for o in objs if "plate" in o.description.lower()][0]
    candidates = [o for o in objs if "bowl" in o.description.lower() and "black" in o.description.lower()]
    if not candidates:
        candidates = [o for o in objs if "bowl" in o.description.lower()]
    candidates.sort(key=lambda o: o.pos[0] ** 2 + o.pos[1] ** 2)
    bowl = candidates[0]
    attempts = 0
    while True:
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            attempts += 1
            if attempts >= 3:
                raise
    robot.place_on(plate)
