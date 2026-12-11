def program(robot):
    objs = robot.objects()
    ramekin = next(o for o in objs if o.category == "ramekin")
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]
    bowl = min(bowls, key=lambda b: math.hypot(b.pos[0] - ramekin.pos[0], b.pos[1] - ramekin.pos[1]))
    robot.grasp(bowl)
    robot.place_on(plate)
