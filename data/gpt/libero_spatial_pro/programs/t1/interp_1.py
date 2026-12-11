def program(robot):
    objects = robot.objects()
    ramekin = next(o for o in objects if o.category == "ramekin")
    plate = next(o for o in objects if o.category == "plate")
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower().split()]
    bowl = min(bowls, key=lambda o: sum(
        (o.pos[i] - ramekin.pos[i]) ** 2 for i in range(3)))
    robot.grasp(bowl)
    robot.place_on(plate)
