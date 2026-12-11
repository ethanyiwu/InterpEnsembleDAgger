def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug" and "white" in o.description.lower()]
    mug = next((o for o in mugs if o.description.lower() == "white mug"), mugs[0] if mugs else None)
    plate = next(o for o in objs if o.category == "plate")
    pudding = next(o for o in objs if "pudding" in o.description.lower())

    if mug is not None:
        robot.grasp(mug)
        robot.place_on(plate)

    robot.grasp(pudding)
    robot.place_at(plate.pos[0] + 0.005, plate.pos[1] + 0.122)
