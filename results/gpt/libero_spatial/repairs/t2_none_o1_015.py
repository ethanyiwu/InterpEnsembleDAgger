def program(robot):
    objects = robot.objects()
    center_x = sum(o.pos[0] for o in objects) / len(objects)
    center_y = sum(o.pos[1] for o in objects) / len(objects)

    bowl = min(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: (o.pos[0] - center_x) ** 2 + (o.pos[1] - center_y) ** 2,
    )
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
