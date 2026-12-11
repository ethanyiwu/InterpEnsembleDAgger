def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects
               if o.category == "mug" and o.description.strip().lower() == "white mug")
    plate = max((o for o in objects if o.category == "plate"),
                key=lambda o: o.pos[1])
    robot.grasp(mug)
    robot.place_on(plate)

    # Retry a clear miss. A correctly positioned mug rejected by the
    # simulator requires knowing its success criterion.
    mug = next(o for o in robot.objects()
               if o.category == "mug" and o.description.strip().lower() == "white mug")
    if any(abs(mug.pos[i] - plate.pos[i]) > (mug.size[i] + plate.size[i]) / 2
           for i in (0, 1)):
        robot.grasp(mug)
        robot.place_on(plate)
