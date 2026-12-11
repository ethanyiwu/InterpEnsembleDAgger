def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    offset = (max(plate.size[1], mug.size[1]) + pudding.size[1]) / 2 + 0.09
    robot.grasp(pudding)
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
