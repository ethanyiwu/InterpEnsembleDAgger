def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plate = next(o for o in objs if o.category == "plate")
    center = (-0.08, 0.0)
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0] - center[0], o.pos[1] - center[1]))
    robot.grasp(bowl)
    robot.place_on(plate)
