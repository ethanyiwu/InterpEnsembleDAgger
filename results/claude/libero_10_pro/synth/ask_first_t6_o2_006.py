def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.category == "mug" and "white" in o.description.lower())
    plate = next(o for o in objs if o.category == "plate")
    pudding = next(o for o in objs if "pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    robot.grasp(pudding)
    robot.place_at(0.150, 0.100)
