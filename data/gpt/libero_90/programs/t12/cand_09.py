def program(robot):
    objects = sorted(robot.objects(), key=lambda o: o.pos[0], reverse=True)
    bowl = next(o for o in objects
                if o.category == "bowl" and "black" in o.description.lower())
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
