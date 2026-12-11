def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    box = next(o for o in objs if o.category == "cookie_box" or "cookie" in o.description)
    plate = next(o for o in objs if o.category == "plate")
    d = lambda a, b: math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])
    bowl = min(bowls, key=lambda b: d(b, box))
    for _ in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            pass
    robot.place_on(plate)
