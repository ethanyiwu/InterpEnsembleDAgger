def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    boxes = [o for o in objects if o.category == "cookie_box"]
    bowl = min(bowls, key=lambda b: min(
        (b.pos[0] - c.pos[0]) ** 2 + (b.pos[1] - c.pos[1]) ** 2
        for c in boxes))
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
