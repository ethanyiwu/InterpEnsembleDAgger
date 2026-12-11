def program(robot):
    objects = robot.objects()
    ramekins = [o for o in objects if o.category == "ramekin"]
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    bowl = min(bowls, key=lambda b: min(
        (b.pos[0] - r.pos[0]) ** 2 + (b.pos[1] - r.pos[1]) ** 2
        for r in ramekins))
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
