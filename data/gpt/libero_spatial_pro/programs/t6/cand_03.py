def program(robot):
    objects = robot.objects()
    boxes = [o for o in objects if o.category == "cookie_box"]
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    bowl = min(bowls, key=lambda b: min(
        sum((b.pos[i] - c.pos[i]) ** 2 for i in (0, 1))
        for c in boxes))
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
