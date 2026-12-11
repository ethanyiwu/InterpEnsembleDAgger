def program(robot):
    objects = sorted(robot.objects(), key=lambda o: math.hypot(*o.pos[:2]))
    bowl = next(o for o in objects
                if {"black", "bowl"} <= set(o.description.lower().split()))
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
