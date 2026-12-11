def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    ramekin = next(o for o in objs if o.category == "ramekin")
    plate = next(o for o in objs if o.category == "plate")
    d = lambda a, b: math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])
    bowl = min(bowls, key=lambda b: d(b, ramekin))
    robot.grasp(bowl)
    robot.place_on(plate)
