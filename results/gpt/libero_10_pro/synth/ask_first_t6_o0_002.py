def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    plate = next(o for o in robot.objects() if o.category == "plate")
    x, y, _ = plate.pos
    offset = (plate.size[1] + pudding.size[1]) / 2 + 0.025
    robot.grasp(pudding)
    robot.place_at(x, y - offset)
