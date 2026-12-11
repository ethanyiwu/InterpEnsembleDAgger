def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects
               if o.category == "mug" and o.description.strip().lower() == "white mug")
    plate = max((o for o in objects if o.category == "plate"),
                key=lambda o: o.pos[1] + o.size[1] / 2)
    robot.grasp(mug)
    robot.place_on(plate)
