def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    plate_pos = tuple(plate.pos)

    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: math.dist(o.pos, plate_pos))
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())
    right_edge = min(o.pos[1] - o.size[1] / 2 for o in (plate, mug))

    robot.grasp(pudding)
    robot.place_at(plate.pos[0], right_edge - pudding.size[1] / 2 - 0.025)
