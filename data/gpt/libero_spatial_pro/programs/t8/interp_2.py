def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    bowl = min(
        (o for o in objects
         if o.category == "bowl" and "black" in o.description.lower().split()),
        key=lambda o: sum((o.pos[i] - plate.pos[i]) ** 2 for i in range(3))
    )
    robot.grasp(bowl)
    robot.place_on(plate)
