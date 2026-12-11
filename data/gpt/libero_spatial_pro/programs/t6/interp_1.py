def program(robot):
    objects = robot.objects()
    box = next(o for o in objects if o.category == "cookie_box")
    plate = next(o for o in objects if o.category == "plate")
    bowl = min(
        (o for o in objects
         if o.category == "bowl" and "black" in o.description.lower().split()),
        key=lambda o: (o.pos[0] - box.pos[0])**2 + (o.pos[1] - box.pos[1])**2
    )
    robot.grasp(bowl)
    robot.place_on(plate)
