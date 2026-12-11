def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    # Estimate the table center from the spread of all objects in both x and y.
    xs = [o.pos[0] for o in objs]
    ys = [o.pos[1] for o in objs]
    cx = (min(xs) + max(xs)) / 2.0
    cy = (min(ys) + max(ys)) / 2.0
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0] - cx, o.pos[1] - cy))
    plate = next(o for o in objs if o.category == "plate")
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
