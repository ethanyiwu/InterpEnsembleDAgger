def program(robot):
    objs = robot.objects()
    plate = [o for o in objs if "plate" in o.description.lower()][0]
    candidates = [o for o in objs if "bowl" in o.description.lower()]
    black = [o for o in candidates if "black" in o.description.lower()]
    if black:
        candidates = black
    candidates.sort(key=lambda o: o.pos[0], reverse=True)
    robot.grasp(candidates[0])
    robot.place_on(plate)
