def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.category == "mug" and "white" in o.description.lower())
    plate = next(o for o in objs if o.category == "plate")
    pudding = next(o for o in objs if "pudding" in o.description.lower())

    # Place the mug on the plate first
    robot.grasp(mug)
    robot.place_on(plate)

    # y points left, so "right of the plate" means decreasing y
    offset = plate.size[1] / 2 + max(pudding.size[0], pudding.size[1]) / 2 + 0.02
    robot.grasp(pudding)
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
