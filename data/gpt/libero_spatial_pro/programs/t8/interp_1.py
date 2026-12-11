def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower().split()]
    bowl = min(bowls, key=lambda o: sum(
        max(0, abs(o.pos[i] - plate.pos[i]) -
            (o.size[i] + plate.size[i]) / 2) ** 2
        for i in (0, 1)))
    robot.grasp(bowl)
    robot.place_on(plate)
