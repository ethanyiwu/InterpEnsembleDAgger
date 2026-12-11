def program(robot):
    objects = robot.objects()
    bowl = min(
        (o for o in objects
         if o.category == "bowl" and "black" in o.description.lower().split()),
        key=lambda o: (abs(o.pos[1]), abs(o.pos[0])),
    )
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
