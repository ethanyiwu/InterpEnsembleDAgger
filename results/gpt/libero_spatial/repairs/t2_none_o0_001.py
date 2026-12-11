def program(robot):
    objects = robot.objects()
    cx, cy = (
        (min(o.pos[i] for o in objects) + max(o.pos[i] for o in objects)) / 2
        for i in (0, 1)
    )
    bowl = min(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: ((o.pos[0] - cx) ** 2 + (o.pos[1] - cy) ** 2,
                       o.pos[0] ** 2 + o.pos[1] ** 2),
    )
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
