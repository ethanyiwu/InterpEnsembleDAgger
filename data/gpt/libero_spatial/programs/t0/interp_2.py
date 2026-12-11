def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    ramekin = next(o for o in objects if o.category == "ramekin")
    bowl = next(
        o for o in objects
        if o.category == "bowl" and "black" in o.description.lower().split()
        and (o.pos[1] - plate.pos[1]) * (o.pos[1] - ramekin.pos[1]) < 0
    )
    robot.grasp(bowl)
    robot.place_on(plate)
