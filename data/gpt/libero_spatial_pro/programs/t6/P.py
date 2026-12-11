def program(robot):
    objects = robot.objects()
    boxes = [o for o in objects if o.category == "cookie_box"]
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    bowl = min(bowls, key=lambda b: min(
        (b.pos[0] - c.pos[0])**2 + (b.pos[1] - c.pos[1])**2
        for c in boxes))
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda p: (p.pos[0] - bowl.pos[0])**2
                              + (p.pos[1] - bowl.pos[1])**2)
    robot.grasp(bowl)
    robot.place_on(plate)
