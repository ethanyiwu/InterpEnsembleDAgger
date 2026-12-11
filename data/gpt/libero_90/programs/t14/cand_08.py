def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    middle = min(bowls, key=lambda b: sum(abs(b.pos[1] - o.pos[1]) for o in bowls))
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(middle)
    robot.place_on(plate)
