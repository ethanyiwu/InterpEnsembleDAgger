def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug" and "white" in o.description.lower()]
    mug = next((o for o in mugs if o.description.lower() == "white mug"), mugs[0])
    plate = next(o for o in objs if o.category == "plate")
    pudding = next(o for o in objs if "pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    # "right" of the plate as seen from the scene camera (facing the robot) is +y
    offset = plate.size[1] / 2 + pudding.size[1] / 2 + 0.02
    robot.grasp(pudding)
    robot.place_at(plate.pos[0], plate.pos[1] + offset)
