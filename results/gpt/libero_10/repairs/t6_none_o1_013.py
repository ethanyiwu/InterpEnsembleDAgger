def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    plate_pos = tuple(plate.pos)
    mug_width = mug.size[1]

    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())
    x, y, _ = plate.pos
    clearance = (max(plate.size[1], mug_width) + pudding.size[1]) / 2

    robot.grasp(pudding)
    robot.place_at(x, y - clearance - 0.035)
