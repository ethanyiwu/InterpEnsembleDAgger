def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.category == "mug" and "white" in o.description.lower())
    plate = next(o for o in objs if o.category == "plate")
    pudding = next(o for o in objs if "pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    # supervisor treats "right of the plate" as +y, just beyond the plate's edge
    offset = plate.size[1] / 2 + pudding.size[1] / 2 + 0.01
    robot.grasp(pudding)
    robot.place_at(plate.pos[0], plate.pos[1] + offset)
