def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    mugs = [o for o in objs if o.category == "mug" and "white" in o.description.lower()]
    mug = next((o for o in mugs if o.description.lower().strip() == "white mug"), mugs[0])
    pudding = next(o for o in objs if "pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    robot.grasp(pudding)
    step = 0.05
    x = round(round(plate.pos[0] / step) * step, 3)
    y = round(math.ceil((plate.pos[1] + 0.1) / step - 1e-9) * step, 3)
    robot.place_at(x, y)
