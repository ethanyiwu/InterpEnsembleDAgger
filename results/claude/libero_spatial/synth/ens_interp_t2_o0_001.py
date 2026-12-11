def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    bowl = min(bowls, key=lambda o: o.pos[0] + o.pos[1])
    plate = next(o for o in objs if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
