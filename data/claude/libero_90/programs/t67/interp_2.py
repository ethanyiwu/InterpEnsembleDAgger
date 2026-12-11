def program(robot):
    objs = robot.objects()
    plate = max((o for o in objs if o.category == "plate"), key=lambda o: o.pos[1])
    mugs = [o for o in objs if o.category == "mug" and "white" in o.description.lower()]
    mug = min(mugs, key=lambda o: math.hypot(o.pos[0] - plate.pos[0], o.pos[1] - plate.pos[1]))
    robot.grasp(mug)
    robot.place_on(plate)
