def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl" and "black" in o.description.lower()]
    middle = min(bowls, key=lambda b: sum(
        (b.pos[0] - o.pos[0])**2 + (b.pos[1] - o.pos[1])**2
        for o in bowls
    ))
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(middle)
    robot.place_on(plate)
