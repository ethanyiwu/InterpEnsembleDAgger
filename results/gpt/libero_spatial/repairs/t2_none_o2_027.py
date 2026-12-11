def program(robot):
    objects = robot.objects()
    center = tuple(
        (min(o.pos[i] - o.size[i] / 2 for o in objects)
         + max(o.pos[i] + o.size[i] / 2 for o in objects)) / 2
        for i in (0, 1)
    )
    bowl = min(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: (o.pos[0] - center[0]) ** 2 + (o.pos[1] - center[1]) ** 2,
    )
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
