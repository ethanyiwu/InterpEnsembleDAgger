def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects
               if o.category == "mug" and o.description.strip().lower() == "white mug")
    plate = min(
        (o for o in objects if o.category == "plate" and o.pos[1] > mug.pos[1]),
        key=lambda o: (o.pos[0] - mug.pos[0])**2 + (o.pos[1] - mug.pos[1])**2
    )
    robot.grasp(mug)
    robot.place_on(plate)
