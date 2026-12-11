def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects
                   if o.category == "box" and "chocolate" in o.description.lower()
                   and "pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(
        plate.pos[0],
        plate.pos[1] - (plate.size[1] + pudding.size[1]) / 2 - 0.02
    )
