def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects
               if o.category == "mug" and o.description == "yellow and white mug")
    plate = max((o for o in objects if o.category == "plate"),
                key=lambda o: (o.pos[0], -o.pos[1]))
    robot.grasp(mug)
    robot.place_on(plate)
