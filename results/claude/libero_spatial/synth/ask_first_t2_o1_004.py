def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    ram = next((o for o in objs if o.category == "ramekin"), None)
    if ram is not None:
        cx, cy = ram.pos[0], ram.pos[1]
    else:
        cx, cy = -0.05, 0.05
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0] - cx, o.pos[1] - cy))
    plate = next(o for o in objs if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
