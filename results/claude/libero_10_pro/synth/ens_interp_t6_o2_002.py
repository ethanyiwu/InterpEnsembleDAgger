def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug"]
    mug = next((o for o in mugs if o.description.lower() == "white mug"), None) \
        or next(o for o in mugs if "white" in o.description.lower())
    plate = next(o for o in objs if o.category == "plate")
    pudding = next(o for o in objs if "pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    robot.grasp(pudding)
    robot.place_at(plate.pos[0] + 0.018, plate.pos[1] + plate.size[1] / 2 + 0.042)
