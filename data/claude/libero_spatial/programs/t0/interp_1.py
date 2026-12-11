def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    ramekin = next(o for o in objs if o.category == "ramekin")
    mid = tuple((a + b) / 2 for a, b in zip(plate.pos, ramekin.pos))
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    bowl = min(bowls, key=lambda o: math.dist(o.pos, mid))
    robot.grasp(bowl)
    robot.place_on(plate)
