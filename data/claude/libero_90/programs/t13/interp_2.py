def program(robot):
    base = (-0.66, 0.0, 0.912)
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    plate = next(o for o in objs if o.category == "plate")
    bowl = min(bowls, key=lambda o: math.dist(o.pos, base))
    robot.grasp(bowl)
    robot.place_on(plate)
