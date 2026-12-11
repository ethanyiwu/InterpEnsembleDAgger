def program(robot):
    objs = robot.objects()
    plate = [o for o in objs if "plate" in o.description.lower()][0]
    candidates = [o for o in objs if o is not plate and "bowl" in o.description.lower()]
    black = [o for o in candidates if "black" in o.description.lower()] or candidates
    front_bowl = sorted(black, key=lambda o: -o.pos[0])[0]
    robot.grasp(front_bowl)
    robot.place_on(plate)
