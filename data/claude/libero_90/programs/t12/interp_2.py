def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plate = next(o for o in objs if o.category == "plate")
    bowl = max(bowls, key=lambda o: math.hypot(o.pos[0], o.pos[1]))
    robot.grasp(bowl)
    robot.place_on(plate)
