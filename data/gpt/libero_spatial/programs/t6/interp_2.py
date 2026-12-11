def program(robot):
    objects = robot.objects()
    cookie = next(o for o in objects if o.category == "cookie_box")
    plate = next(o for o in objects if o.category == "plate")
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    bowl = min(bowls, key=lambda o: sum(
        max(0, abs(o.pos[i] - cookie.pos[i])
            - (o.size[i] + cookie.size[i]) / 2) ** 2
        for i in range(3)))
    robot.grasp(bowl)
    robot.place_on(plate)
