def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects
               if o.category == "mug" and o.description == "yellow and white mug")
    right_plate = min((o for o in objects if o.category == "plate"),
                      key=lambda o: o.pos[1] + 0.25 * o.pos[0])
    robot.grasp(mug)
    robot.place_on(right_plate)
