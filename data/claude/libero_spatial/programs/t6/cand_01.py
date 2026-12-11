def program(robot):
    objs = robot.objects()
    box = next(o for o in objs if o.category == "cookie_box" or "cookie" in o.description)
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0] - box.pos[0], o.pos[1] - box.pos[1]))
    robot.grasp(bowl)
    robot.place_on(plate)
