def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())
    clearance = (plate.size[1] + pudding.size[1]) / 2 + 0.008
    target_y = min(0.13, max(0.10, plate.pos[1] + clearance))

    robot.grasp(pudding)
    robot.place_at(0.15, target_y)
