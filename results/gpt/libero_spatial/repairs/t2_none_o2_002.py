def program(robot):
    objects = robot.objects()
    cx = (min(o.pos[0] for o in objects) + max(o.pos[0] for o in objects)) / 2
    cy = (min(o.pos[1] for o in objects) + max(o.pos[1] for o in objects)) / 2
    bowl = min(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: (o.pos[0] - cx) ** 2 + (o.pos[1] - cy) ** 2,
    )
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
