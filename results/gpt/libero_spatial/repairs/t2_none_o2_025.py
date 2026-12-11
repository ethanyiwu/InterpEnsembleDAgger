def program(robot):
    objects = robot.objects()
    center = [
        (
            min(o.pos[i] - o.size[i] / 2 for o in objects)
            + max(o.pos[i] + o.size[i] / 2 for o in objects)
        ) / 2
        for i in range(2)
    ]
    bowl = min(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: sum((o.pos[i] - center[i]) ** 2 for i in range(2)),
    )
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
