def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    bowl = min(bowls, key=lambda o: o.pos[0])
    robot.grasp(bowl)
    robot.place_on(plate)
