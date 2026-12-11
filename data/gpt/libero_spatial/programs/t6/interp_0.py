def program(robot):
    objects = robot.objects()
    box = next(o for o in objects if o.category == "cookie_box")
    plate = next(o for o in objects if o.category == "plate")
    bowl = min(
        (o for o in objects
         if o.category == "bowl" and "black" in o.description.lower().split()),
        key=lambda o: sum((a - b) ** 2 for a, b in zip(o.pos, box.pos))
    )
    robot.grasp(bowl)
    robot.place_on(plate)
