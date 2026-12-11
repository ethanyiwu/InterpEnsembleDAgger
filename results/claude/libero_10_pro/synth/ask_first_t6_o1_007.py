def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug" and "white" in o.description.lower()]
    mug = next((o for o in mugs if o.description.lower() == "white mug"), mugs[0])
    plate = next(o for o in objs if o.category == "plate")
    pudding = next(o for o in objs if "pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    y = max(0.10, plate.pos[1] + plate.size[1] / 2 + 0.015)
    robot.grasp(pudding)
    robot.place_at(0.15, y)
