def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    ramekin = next(o for o in objects if o.category == "ramekin")
    axis = tuple(ramekin.pos[i] - plate.pos[i] for i in range(3))
    length2 = sum(v * v for v in axis)
    midpoint = tuple((plate.pos[i] + ramekin.pos[i]) / 2 for i in range(3))
    bowls = [
        o for o in objects
        if o.category == "bowl" and "black" in o.description.lower()
        and 0 <= sum((o.pos[i] - plate.pos[i]) * axis[i]
                     for i in range(3)) <= length2
    ]
    bowl = min(bowls, key=lambda o: sum(
        (o.pos[i] - midpoint[i]) ** 2 for i in range(3)))
    robot.grasp(bowl)
    robot.place_on(plate)
