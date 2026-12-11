def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())

    x, y, _ = plate.pos
    offset = max(0.18, (plate.size[1] + pudding.size[1]) / 2 + 0.04)
    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(x, y - offset)
