def program(robot):
    objects = robot.objects()
    bowl = max(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: o.pos[0] + o.size[0] / 2
    )
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
