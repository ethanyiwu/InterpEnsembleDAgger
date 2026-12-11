def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plate = next(o for o in objs if o.category == "plate")
    box = next((o for o in objs if o.category == "cookie_box"), None)
    ref = box.pos if box else (-0.08, 0.08)
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0] - ref[0], o.pos[1] - ref[1]))
    robot.grasp(bowl)
    robot.place_on(plate)
