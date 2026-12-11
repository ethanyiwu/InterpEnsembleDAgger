def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl" and "black" in o.description.lower()]
    bowl = min(bowls, key=lambda b: sum(
        math.hypot(b.pos[0] - o.pos[0], b.pos[1] - o.pos[1])
        for o in bowls
    ))
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
