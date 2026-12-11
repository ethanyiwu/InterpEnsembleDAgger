def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    cx, cy = -0.05, 0.0
    bowl = min(bowls, key=lambda o: (o.pos[0] - cx) ** 2 + (o.pos[1] - cy) ** 2)
    plate = next(o for o in objs if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
