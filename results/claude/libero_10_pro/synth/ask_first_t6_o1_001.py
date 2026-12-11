def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug" and "white" in o.description.lower()]
    mug = next((o for o in mugs if o.description.lower() == "white mug"), mugs[0])
    plate = next(o for o in objs if o.category == "plate")
    pudding = next(o for o in objs if "pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    # "right" from the robot's view is -y (y points left)
    offset = plate.size[1] / 2 + max(pudding.size[0], pudding.size[1]) / 2 + 0.04
    robot.grasp(pudding)
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
