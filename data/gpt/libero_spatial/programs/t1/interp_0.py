def program(robot):
    objects = robot.objects()
    ramekin = next(o for o in objects if o.category == "ramekin")
    plate = next(o for o in objects if o.category == "plate")
    bowl = min(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: (o.pos[0] - ramekin.pos[0])**2 + (o.pos[1] - ramekin.pos[1])**2,
    )
    robot.grasp(bowl)
    robot.place_on(plate)
