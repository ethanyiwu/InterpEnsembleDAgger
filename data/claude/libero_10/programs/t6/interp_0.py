def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    mug = next(o for o in objs if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objs if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    offset = plate.size[1] / 2 + max(pudding.size[0], pudding.size[1]) / 2 + 0.05
    robot.grasp(pudding)
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
