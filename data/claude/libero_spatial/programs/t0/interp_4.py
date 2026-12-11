def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    ramekin = next(o for o in objs if o.category == "ramekin")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    bowl = min(bowls, key=lambda b: math.dist(b.pos, plate.pos) + math.dist(b.pos, ramekin.pos))
    robot.grasp(bowl)
    robot.place_on(plate)
