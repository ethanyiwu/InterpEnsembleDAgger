def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    cx = sum(o.pos[0] for o in objects) / len(objects)
    cy = sum(o.pos[1] for o in objects) / len(objects)
    bowl = min(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: (
            (o.pos[0] - cx) ** 2 + (o.pos[1] - cy) ** 2,
            o.pos[0] ** 2 + o.pos[1] ** 2,
        ),
    )
    robot.grasp(bowl)
    robot.place_on(plate)
