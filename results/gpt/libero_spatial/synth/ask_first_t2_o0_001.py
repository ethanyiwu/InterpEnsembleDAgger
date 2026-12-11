def program(robot):
    objects = robot.objects()
    x, y = (
        (min(o.pos[i] for o in objects) + max(o.pos[i] for o in objects)) / 2
        for i in (0, 1)
    )
    bowl = min(
        (o for o in objects
         if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: ((o.pos[0] - x) ** 2 + (o.pos[1] - y) ** 2, o.pos),
    )
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
