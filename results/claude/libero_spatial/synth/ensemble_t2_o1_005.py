def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    plate = next(o for o in objs if o.category == "plate")
    cx, cy = -0.07, -0.05
    bowl = min(bowls, key=lambda b: math.hypot(b.pos[0] - cx, b.pos[1] - cy))
    for _ in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            pass
    robot.place_on(plate)
