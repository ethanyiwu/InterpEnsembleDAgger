def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects
               if o.category == "mug" and o.description.strip().lower() == "white mug")
    left_plate = max((o for o in objects if o.category == "plate"),
                     key=lambda o: o.pos[1])
    # The failed run already chose this plate. Diagnosing the failure
    # requires the mug's final pose or the simulator's success criterion.
    robot.grasp(mug)
    robot.place_on(left_plate)
